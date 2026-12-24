#!/usr/bin/env python3
"""Steward document index: SQLite + full-text search, duplicate detection,
keyword search, upcoming follow-ups, monthly precis logs, opportunity lists,
and clean junk-mail discard/restore (discarded documents leave the active index).

Standard library only (Python 3.9+ with SQLite FTS5).

Usage:
  steward_index.py [--root DIR] init
  steward_index.py hash FILE
  steward_index.py [--root DIR] add RECORD.json
  steward_index.py [--root DIR] update DOC_ID RECORD.json
  steward_index.py [--root DIR] search "words"
  steward_index.py [--root DIR] due [--days 30]
  steward_index.py [--root DIR] monthly YYYY-MM
  steward_index.py [--root DIR] master
  steward_index.py [--root DIR] opportunities [--days N]   # open opportunities, soonest expiry first
  steward_index.py [--root DIR] discard DOC_ID [--reason TEXT] [--grace-days 30]
  steward_index.py [--root DIR] restore DOC_ID
  steward_index.py [--root DIR] discarded
"""
import argparse, datetime as dt, hashlib, json, os, sqlite3, sys

STATUSES = {"received", "filed", "action_prepared", "awaiting_approval",
            "waiting_on_other_party", "done", "no_action_needed", "suspense", "discarded"}
REQUIRED = ["doc_id", "sha256_original", "received_at", "processed_at", "channel",
            "entity", "issuer", "doc_type", "category", "required_action",
            "status", "precis", "encrypted"]
CLOSED = {"done", "no_action_needed", "discarded"}


def paths(root):
    idx = os.path.join(root, "index")
    return idx, os.path.join(idx, "steward.sqlite"), os.path.join(idx, "documents.jsonl")


def connect(root):
    idx, db, _ = paths(root)
    os.makedirs(idx, exist_ok=True)
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    migrate(con)
    return con


def migrate(con):
    """Add v1.2 columns to an index created by an earlier version."""
    if not con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='documents'").fetchone():
        return
    cols = {r["name"] for r in con.execute("PRAGMA table_info(documents)")}
    for col, decl in (("is_opportunity", "INTEGER DEFAULT 0"), ("offer_expires", "TEXT"),
                      ("interest", "TEXT"), ("is_junk", "INTEGER DEFAULT 0"),
                      ("discarded_at", "TEXT"), ("status_before_discard", "TEXT"),
                      ("ocr_before_discard", "TEXT")):
        if col not in cols:
            con.execute(f"ALTER TABLE documents ADD COLUMN {col} {decl}")
    con.commit()


def init(root):
    for sub in ("inbox", "originals", "index", "precis", "rules", "suspense"):
        os.makedirs(os.path.join(root, sub), exist_ok=True)
    con = connect(root)
    con.executescript("""
    CREATE TABLE IF NOT EXISTS documents (
        doc_id TEXT PRIMARY KEY,
        sha256_original TEXT NOT NULL,
        sha256_text TEXT,
        received_at TEXT NOT NULL,
        document_date TEXT,
        processed_at TEXT NOT NULL,
        channel TEXT,
        source_ref TEXT,
        entity TEXT,
        issuer TEXT,
        addressee TEXT,
        doc_type TEXT,
        category TEXT,
        topics TEXT,
        keywords TEXT,
        amount REAL,
        due_date TEXT,
        expiry_date TEXT,
        response_deadline TEXT,
        required_action TEXT,
        action_taken TEXT,
        action_taken_at TEXT,
        status TEXT,
        next_check TEXT,
        follow_owner TEXT,
        filed_path TEXT,
        encrypted INTEGER,
        precis TEXT,
        owner_bot TEXT,
        record_json TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS ix_sha_orig ON documents(sha256_original);
    CREATE INDEX IF NOT EXISTS ix_sha_text ON documents(sha256_text);
    CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts USING fts5(
        doc_id UNINDEXED, precis, issuer, category, topics, keywords, ocr_text, entity
    );
    """)
    migrate(con)
    print("initialized", root)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def joinlist(v):
    if isinstance(v, list):
        return ", ".join(str(x) for x in v)
    return v or ""


def next_check_of(rec):
    fu = rec.get("follow_up") or {}
    if fu.get("resolved_at"):
        return None
    if fu.get("next_check"):
        return fu["next_check"]
    dates = [d for d in (rec.get("due_date"), rec.get("response_deadline"), rec.get("expiry_date")) if d]
    return min(dates) if dates else None


def validate(rec):
    missing = [k for k in REQUIRED if k not in rec or rec[k] in (None, "")]
    if missing:
        sys.exit("missing required fields: " + ", ".join(missing))
    if rec["status"] not in STATUSES:
        sys.exit("invalid status: " + str(rec["status"]))
    for k in ("sha256_original", "sha256_text"):
        v = rec.get(k)
        if v and (len(v) != 64 or any(c not in "0123456789abcdef" for c in v.lower())):
            sys.exit(k + " must be a 64-character hex SHA-256")
    for ref in rec.get("key_refs") or []:
        if len(str(ref.get("last4", ""))) > 4:
            sys.exit("key_refs must store last 4 characters only")


def find_duplicate(con, rec):
    row = con.execute(
        "SELECT doc_id FROM documents WHERE sha256_original = ? OR (? IS NOT NULL AND sha256_text = ?)",
        (rec["sha256_original"], rec.get("sha256_text"), rec.get("sha256_text"))).fetchone()
    return row["doc_id"] if row else None


def write_row(con, rec, ocr_text, replace=False):
    fu = rec.get("follow_up") or {}
    st = rec.get("storage") or {}
    vals = (
        rec["doc_id"], rec["sha256_original"], rec.get("sha256_text"), rec["received_at"],
        rec.get("document_date"), rec["processed_at"], rec["channel"], rec.get("source_ref"),
        rec["entity"], rec["issuer"], rec.get("addressee"), rec["doc_type"], rec["category"],
        joinlist(rec.get("topics")), joinlist(rec.get("keywords")), rec.get("amount"),
        rec.get("due_date"), rec.get("expiry_date"), rec.get("response_deadline"),
        rec["required_action"], rec.get("action_taken"), rec.get("action_taken_at"), rec["status"],
        next_check_of(rec), fu.get("owner"), st.get("filed_path"), int(bool(rec["encrypted"])),
        rec["precis"], rec.get("owner_bot", "Steward"), json.dumps(rec, ensure_ascii=False),
    )
    verb = "INSERT OR REPLACE" if replace else "INSERT"
    con.execute(verb + " INTO documents (doc_id, sha256_original, sha256_text, received_at, document_date, "
                "processed_at, channel, source_ref, entity, issuer, addressee, doc_type, category, topics, "
                "keywords, amount, due_date, expiry_date, response_deadline, required_action, action_taken, "
                "action_taken_at, status, next_check, follow_owner, filed_path, encrypted, precis, owner_bot, "
                "record_json) VALUES (" + ",".join("?" * len(vals)) + ")", vals)
    opp = rec.get("opportunity") or {}
    con.execute("UPDATE documents SET is_opportunity = ?, offer_expires = ?, interest = ?, is_junk = ? WHERE doc_id = ?",
                (int(bool(rec.get("is_opportunity"))), opp.get("offer_expires"), opp.get("interest"),
                 int(bool(rec.get("is_junk"))), rec["doc_id"]))
    if rec["status"] == "discarded":
        con.execute("DELETE FROM documents_fts WHERE doc_id = ?", (rec["doc_id"],))
    con.execute("DELETE FROM documents_fts WHERE doc_id = ?", (rec["doc_id"],))
    con.execute("INSERT INTO documents_fts VALUES (?,?,?,?,?,?,?,?)", (
        rec["doc_id"], rec["precis"], rec["issuer"], rec["category"], joinlist(rec.get("topics")),
        joinlist(rec.get("keywords")), ocr_text or "", rec["entity"]))
    con.commit()


def append_log(root, event, rec):
    _, _, log = paths(root)
    with open(log, "a", encoding="utf-8") as f:
        f.write(json.dumps({"event": event, "logged_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                            "record": rec}, ensure_ascii=False) + "\n")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def add(root, path):
    rec = load(path)
    ocr = rec.pop("ocr_text", "")
    validate(rec)
    con = connect(root)
    if con.execute("SELECT 1 FROM documents WHERE doc_id = ?", (rec["doc_id"],)).fetchone():
        sys.exit("doc_id already exists: " + rec["doc_id"] + " (use update)")
    dup = find_duplicate(con, rec)
    if dup:
        print(json.dumps({"duplicate_of": dup, "action": "not filed again; link as related_docs"}))
        sys.exit(3)
    write_row(con, rec, ocr)
    append_log(root, "add", rec)
    print("added", rec["doc_id"])


def update(root, doc_id, path):
    patch = load(path)
    ocr = patch.pop("ocr_text", None)
    con = connect(root)
    row = con.execute("SELECT record_json FROM documents WHERE doc_id = ?", (doc_id,)).fetchone()
    if not row:
        sys.exit("unknown doc_id: " + doc_id)
    rec = json.loads(row["record_json"])
    rec.update(patch)
    rec["doc_id"] = doc_id
    validate(rec)
    if ocr is None:
        old = con.execute("SELECT ocr_text FROM documents_fts WHERE doc_id = ?", (doc_id,)).fetchone()
        ocr = old["ocr_text"] if old else ""
    write_row(con, rec, ocr, replace=True)
    append_log(root, "update", rec)
    print("updated", doc_id)


def search(root, query):
    con = connect(root)
    terms = " ".join('"' + t.replace('"', '') + '"' for t in query.split())
    rows = con.execute("""
        SELECT d.doc_id, d.received_at, d.issuer, d.category, d.status, d.precis, d.filed_path
        FROM documents_fts f JOIN documents d ON d.doc_id = f.doc_id
        WHERE documents_fts MATCH ? ORDER BY rank""", (terms,)).fetchall()
    for r in rows:
        print(" | ".join(str(r[k] or "") for k in r.keys()))
    print(f"{len(rows)} result(s)")


def opportunities(root, days=None):
    con = connect(root)
    rows = con.execute("SELECT doc_id, issuer, offer_expires, interest, status, precis FROM documents "
                       "WHERE is_opportunity = 1 AND status != 'discarded' ORDER BY offer_expires IS NULL, offer_expires, received_at").fetchall()
    today = dt.date.today()
    n = 0
    for r in rows:
        if r["status"] in ("done", "no_action_needed") or r["interest"] == "not_interested":
            continue
        exp = r["offer_expires"]
        if days is not None and exp:
            try:
                if dt.date.fromisoformat(exp[:10]) > today + dt.timedelta(days=days):
                    continue
            except ValueError:
                pass
        n += 1
        flag = ""
        if exp:
            try:
                flag = "EXPIRED " if dt.date.fromisoformat(exp[:10]) < today else ""
            except ValueError:
                pass
        print(f"{flag}expires {exp or '-'} | {r['doc_id']} | {r['issuer']} | interest: {r['interest'] or 'unknown'} | {r['status']} | {r['precis']}")
    print(f"{n} open opportunit{'y' if n == 1 else 'ies'}")


def discard(root, doc_id, reason, grace_days):
    con = connect(root)
    row = con.execute("SELECT record_json, status FROM documents WHERE doc_id = ?", (doc_id,)).fetchone()
    if not row:
        sys.exit("unknown doc_id: " + doc_id)
    if row["status"] == "discarded":
        sys.exit(doc_id + " is already discarded")
    rec = json.loads(row["record_json"])
    now = dt.datetime.now().astimezone()
    d = rec.get("discard") or {}
    d.update({"decision": "discard", "discarded_at": now.isoformat(timespec="seconds"), "reason": reason,
              "purge_after": (now.date() + dt.timedelta(days=grace_days)).isoformat(), "restored_at": None})
    rec["discard"] = d
    rec["status"] = "discarded"
    fts = con.execute("SELECT ocr_text FROM documents_fts WHERE doc_id = ?", (doc_id,)).fetchone()
    con.execute("UPDATE documents SET status = 'discarded', discarded_at = ?, status_before_discard = ?, "
                "ocr_before_discard = ?, next_check = NULL, record_json = ? WHERE doc_id = ?",
                (d["discarded_at"], row["status"], fts["ocr_text"] if fts else "", json.dumps(rec, ensure_ascii=False), doc_id))
    con.execute("DELETE FROM documents_fts WHERE doc_id = ?", (doc_id,))
    con.commit()
    append_log(root, "discard", rec)
    os.makedirs(os.path.join(root, "discarded"), exist_ok=True)
    print(f"discarded {doc_id}; removed from active search index. Move its files out of the archive "
          f"(local copy to discarded/, cloud copy to cloud trash). Recoverable until {d['purge_after']}.")


def restore(root, doc_id):
    con = connect(root)
    row = con.execute("SELECT * FROM documents WHERE doc_id = ?", (doc_id,)).fetchone()
    if not row:
        sys.exit("unknown doc_id: " + doc_id)
    if row["status"] != "discarded":
        sys.exit(doc_id + " is not discarded")
    rec = json.loads(row["record_json"])
    rec["status"] = row["status_before_discard"] or "filed"
    d = rec.get("discard") or {}
    d.update({"decision": "keep", "restored_at": dt.datetime.now().astimezone().isoformat(timespec="seconds")})
    rec["discard"] = d
    con.execute("UPDATE documents SET status = ?, discarded_at = NULL, next_check = ?, record_json = ? WHERE doc_id = ?",
                (rec["status"], next_check_of(rec), json.dumps(rec, ensure_ascii=False), doc_id))
    con.execute("DELETE FROM documents_fts WHERE doc_id = ?", (doc_id,))
    con.execute("INSERT INTO documents_fts VALUES (?,?,?,?,?,?,?,?)", (
        doc_id, rec["precis"], rec["issuer"], rec["category"], joinlist(rec.get("topics")),
        joinlist(rec.get("keywords")), row["ocr_before_discard"] or "", rec["entity"]))
    con.commit()
    append_log(root, "restore", rec)
    print(f"restored {doc_id} (status {rec['status']}). Move its files back into the archive.")


def discarded(root):
    con = connect(root)
    rows = con.execute("SELECT doc_id, received_at, issuer, discarded_at, record_json FROM documents "
                       "WHERE status = 'discarded' ORDER BY discarded_at").fetchall()
    for r in rows:
        d = (json.loads(r["record_json"]).get("discard") or {})
        print(f"{r['doc_id']} | received {(r['received_at'] or '')[:10]} | {r['issuer']} | discarded {(r['discarded_at'] or '')[:10]} | "
              f"purge after {d.get('purge_after') or '-'} | {d.get('reason') or ''}")
    print(f"{len(rows)} discarded document(s)")


def due(root, days):
    con = connect(root)
    today = dt.date.today()
    end = today + dt.timedelta(days=days)
    rows = con.execute("SELECT doc_id, next_check, follow_owner, status, precis FROM documents "
                       "WHERE next_check IS NOT NULL ORDER BY next_check").fetchall()
    n = 0
    for r in rows:
        if r["status"] in CLOSED:
            continue
        try:
            d = dt.date.fromisoformat(r["next_check"][:10])
        except ValueError:
            continue
        if d <= end:
            n += 1
            flag = "OVERDUE " if d < today else ""
            print(f"{flag}{r['next_check']} | {r['doc_id']} | {r['follow_owner'] or 'Steward'} | {r['status']} | {r['precis']}")
    print(f"{n} follow-up(s) within {days} day(s)")


def monthly(root, ym):
    con = connect(root)
    rows = con.execute("SELECT * FROM documents WHERE substr(received_at, 1, 7) = ? AND status != 'discarded' ORDER BY received_at, doc_id",
                       (ym,)).fetchall()
    month_name = dt.date.fromisoformat(ym + "-01").strftime("%B %Y")
    closed = sum(1 for r in rows if r["status"] in CLOSED)
    awaiting = [r for r in rows if r["status"] == "awaiting_approval"]
    suspense = [r for r in rows if r["status"] == "suspense"]
    openfu = sum(1 for r in rows if r["next_check"] and r["status"] not in CLOSED)
    out = [f"# Steward Monthly Precis Log - {ym} ({month_name})", "",
           f"Documents this month: {len(rows)} | Done / no action: {closed} | "
           f"Awaiting approval: {len(awaiting)} | Open follow-ups: {openfu}", "",
           "| Received | Doc ID | Entity | Issuer | Category | Precis | Status | Next follow-up | File |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append("| " + " | ".join([
            (r["received_at"] or "")[:10], r["doc_id"], r["entity"] or "", r["issuer"] or "",
            r["category"] or "", (r["precis"] or "").replace("|", "/"), r["status"] or "",
            r["next_check"] or "-", r["filed_path"] or "-"]) + " |")
    if awaiting:
        out += ["", "## Awaiting approval"] + [f"- {r['doc_id']}: {r['action_taken'] or r['precis']}" for r in awaiting]
    if suspense:
        out += ["", "## Open questions (Suspense)"] + [f"- {r['doc_id']}: {r['precis']}" for r in suspense]
    os.makedirs(os.path.join(root, "precis"), exist_ok=True)
    p = os.path.join(root, "precis", ym + ".md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("wrote", p, f"({len(rows)} documents)")


def master(root):
    con = connect(root)
    rows = con.execute("SELECT * FROM documents WHERE status != 'discarded' ORDER BY received_at, doc_id").fetchall()
    out = ["# Steward Master Index", "", f"Documents: {len(rows)}", "",
           "| Received | Doc ID | Entity | Category | Issuer | Status | Precis | File |",
           "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append("| " + " | ".join([(r["received_at"] or "")[:10], r["doc_id"], r["entity"] or "",
                   r["category"] or "", r["issuer"] or "", r["status"] or "",
                   (r["precis"] or "").replace("|", "/"), r["filed_path"] or "-"]) + " |")
    p = os.path.join(root, "index", "master-index.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("wrote", p)


def main():
    ap = argparse.ArgumentParser(description="Steward document index")
    ap.add_argument("--root", default="steward-documents")
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("init")
    h = sp.add_parser("hash"); h.add_argument("file")
    a = sp.add_parser("add"); a.add_argument("record")
    u = sp.add_parser("update"); u.add_argument("doc_id"); u.add_argument("record")
    s = sp.add_parser("search"); s.add_argument("query")
    d = sp.add_parser("due"); d.add_argument("--days", type=int, default=30)
    m = sp.add_parser("monthly"); m.add_argument("month")
    sp.add_parser("master")
    o = sp.add_parser("opportunities"); o.add_argument("--days", type=int, default=None)
    x = sp.add_parser("discard"); x.add_argument("doc_id"); x.add_argument("--reason", default="junk mail"); x.add_argument("--grace-days", type=int, default=30)
    y = sp.add_parser("restore"); y.add_argument("doc_id")
    sp.add_parser("discarded")
    args = ap.parse_args()
    if args.cmd == "init": init(args.root)
    elif args.cmd == "hash": print(sha256_file(args.file))
    elif args.cmd == "add": add(args.root, args.record)
    elif args.cmd == "update": update(args.root, args.doc_id, args.record)
    elif args.cmd == "search": search(args.root, args.query)
    elif args.cmd == "due": due(args.root, args.days)
    elif args.cmd == "monthly": monthly(args.root, args.month)
    elif args.cmd == "master": master(args.root)
    elif args.cmd == "opportunities": opportunities(args.root, args.days)
    elif args.cmd == "discard": discard(args.root, args.doc_id, args.reason, args.grace_days)
    elif args.cmd == "restore": restore(args.root, args.doc_id)
    elif args.cmd == "discarded": discarded(args.root)


if __name__ == "__main__":
    main()
