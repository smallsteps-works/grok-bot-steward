# Grok Bot Steward — Document Analyst, Précis Writer & Concierge

> **Create your Steward Grok Bot in one step:** Paste this link into your Grok Bot and say:
>
> **"Apply the plan at https://github.com/smallsteps-works/grok-bot-steward to create my Steward Grok Bot."**
>
> Prefer the article version? Paste the link to [ARTICLE.md](https://github.com/smallsteps-works/grok-bot-steward/blob/main/ARTICLE.md) instead and say: **"Create my Steward Grok Bot using this article."**

**Hand your bot any document — a phone photo of a letter, a scan, a PDF, an email, or a portal download — and it tells you in one plain sentence what it is and what it did about it, takes care of whatever the document requires, files it where you can find it again, and remembers every deadline.**

Steward expands the structured organization and memory architecture of the [Bookkeeping Accountant Grok Bot](https://github.com/smallsteps-works/grok-bot-accountant) from money documents to **any and all documents you receive or encounter**.

---

## Quick Start

### Option A: Create a Brand-New Steward Grok Bot

1. Open a new **Grok Bot** chat.
2. Paste this one sentence:

> **Apply the plan at https://github.com/smallsteps-works/grok-bot-steward to create my Steward Grok Bot.**

3. Answer one friendly question at a time (where your documents should live, how paper mail usually reaches you, and which entities you keep separate, such as personal and business). If you're on a computer, Steward also asks whether you have a scanner and, if so, offers to set up one-button **"Scan to Grok Bot"** scanning.
4. Send your first document — a photo, scan, PDF, or forwarded email.

### Option B: Add Steward to an Existing Grok Bot

Already have an assistant bot that handles some of your paperwork? **Do not start over.**

1. Open that bot's chat.
2. Paste the raw link to the full manual:
   `https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/universal-grok-bot-steward.md`
3. Say:

> **Apply the Steward document system from this manual without overwriting or losing any of my current files, folders, rules, or memory.**

The bot takes a non-destructive backup first, keeps everything you already have, and adds Steward's intake, filing, précis, memory, and follow-up system on top.

---

## What Steward Does for Every Document

| Step | What Happens |
|---|---|
| **1. Intake (cross-platform)** | Accepts documents from **iPhone/iPad** (HEIC/HEIF, Files and Notes scans), **Android** (JPG/PNG/WebP, Google Drive, Samsung, and Pixel scan PDFs), **desktop scanners** (PDF/TIFF), computer files, **email attachments**, and **web portals**. Straightens and cleans photos, converts everything into a **searchable PDF** with OCR, and computes a **SHA-256 fingerprint** so the same document is never filed twice. |
| **2. Classify** | Decides the document type (bill, notice, contract, registration, insurance, legal, medical, tax, correspondence, and so on), which entity it belongs to (personal, a business, a household member), and the sender. |
| **3. Explain** | Writes a **one-sentence, plain-English précis**: what the document is and what was done or still needs to be done. |
| **4. Act** | Takes care of the document's requirements as far as safely possible. Reversible work (filing, indexing, drafting replies, preparing forms, setting reminders) happens right away. Payments, filings, signatures, and messages to other people **always wait for your explicit approval**. |
| **5. Follow up** | Sets a logical follow-up schedule for anything with a due date, expiry, renewal, response deadline, or pending outcome. |
| **6. File** | Saves the file by **month and year** under numbered topic categories, with a standard filename, kept separate per entity. Existing bills and tax receipts stay where they are and are linked, not duplicated. |
| **7. Remember** | Stores the full structured tracking record (date/time received and processed, source, category, topics and keywords, action taken, status, follow-up, file location, and more) in a searchable local index and system memory — not just the one-sentence précis. |
| **8. Improve itself** | A monthly **Innovation Scout** looks for better document-workflow, OCR, memory, and automation ideas (including updates in `smallsteps-works` repositories and broader agent tooling), adopts safe internal improvements with a changelog, and proposes larger upgrades to you. |
| **9. Opportunity documents** | Offers, deals, ventures, and pitches are classified as opportunities, and any offer expiration goes in the one-sentence précis. If you say you're interested, Steward compares the option with the best actual opportunities available to you on that topic, points out how competitors differ, reports current time limits and historical trends for similar offers, and checks with the Bookkeeping Accountant bot whether it is feasible given your current obligations and past cash flow. |
| **10. Junk mail discard** | When a document looks like junk mail, Steward always offers to discard it, and if you choose to, removes it cleanly so it doesn't clutter your Drive archive or active index. |
| **11. "Scan to Grok Bot" desktop scanner auto-intake** | If you have a desktop scanner, Steward helps you create a default **"Scan to Grok Bot"** scanner button that saves to a dedicated folder. A new file in that folder automatically triggers Grok Bot to upload and process the scan — through a cloud-synced `Documents / 00 Inbox` folder, a local folder watcher that emails the bot, or a folder watcher that calls a webhook — and you get the one-sentence précis. On a shared computer, each scan is deleted from the local folder as soon as the logged-in user's Grok Bot confirms receipt, so no leftover documents stay on disk. |
| **12. Portal logins, easy 2FA, and paperless delivery** | When a document points to an online portal, Steward checks the Vault and, if no login is saved and access helps, asks you securely for the login and saves it to the Vault for future use (never in notes, memory, or files). When setting up or updating portal accounts with your approval, it sets two-factor authentication to email, or to text message (SMS) if you have a Mac, where possible. Wherever an issuer offers paperless delivery, it prefers electronic delivery, confirming with you where required. |
| **13. Works with your other bots (v1.5)** | Hands domain-specific documents to specialist bots you run (accounting, personal finance, receipts/tax, subscriptions, email follow-ups, calendar, licensing, property, keep-alive logins, backups) and records the owning bot so two bots never chase the same item. Cross-logs warranties, serial numbers, policies, deeds, and other durable references to an important-records index if you keep one. |
| **14. Smarter follow-ups and checks (v1.5)** | Tells real replies apart from auto-replies, flags "waiting on them" threads as stale after a promised date or 5 business days, and drafts polite nudges for your approval. Checks discounts and prices on opportunities, quotes, and renewals. Marks used verification-code emails by message ID only so cleanup can trash them. Flags dormant-risk portals and renewals or price increases for review, respecting services you chose to keep. |
| **15. Quiet, efficient, and safely updated (v1.5)** | Keeps per-source watermarks, prefers event triggers and connectors, stays silent on empty sweeps, and checks status in shared memory before contacting other bots or you. The Innovation Scout runs a supply-chain security screen before adopting any third-party skill, script, or tool. |

---

## Repository Contents

| File | Purpose | Raw Link |
|---|---|---|
| [universal-grok-bot-steward.md](universal-grok-bot-steward.md) | Complete Operating Manual & blueprint for creating a Steward Grok Bot | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/universal-grok-bot-steward.md) |
| [ARTICLE.md](ARTICLE.md) | Brief public article explaining Steward, with setup directions at the top | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/ARTICLE.md) |
| [templates/document-record-schema.json](templates/document-record-schema.json) | JSON Schema for the structured document-tracking record | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/templates/document-record-schema.json) |
| [templates/monthly-precis-template.md](templates/monthly-precis-template.md) | Template for the monthly précis log (`YYYY-MM.md`) | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/templates/monthly-precis-template.md) |
| [templates/standing-rules-template.md](templates/standing-rules-template.md) | Template for standing rules learned from your answers | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/templates/standing-rules-template.md) |
| [CHANGELOG.md](CHANGELOG.md) | Version history of this public blueprint | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/CHANGELOG.md) |
| [templates/categories.md](templates/categories.md) | Starter numbered category lists (personal and business) | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/templates/categories.md) |
| [scripts/steward_index.py](scripts/steward_index.py) | Small standard-library Python tool: SQLite full-text index, duplicate check, search, and monthly précis generation | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/scripts/steward_index.py) |

**Companion repositories:**
- **Bookkeeping & Accounting Bot:** [https://github.com/smallsteps-works/grok-bot-accountant](https://github.com/smallsteps-works/grok-bot-accountant)
- **Engineering Bot:** [https://github.com/smallsteps-works/grok-bot-engineer](https://github.com/smallsteps-works/grok-bot-engineer)
- **X Article:** <!-- X_ARTICLE_URL --> *(Published article link goes here.)*

---

## License & Disclaimer

Released under the [MIT License](LICENSE).

Steward is a general-purpose organizing and concierge framework. It is not legal, tax, medical, or financial advice. Deadlines from courts, tax authorities, licensing boards, insurers, and lenders can carry serious consequences; review anything important and consult a qualified professional when needed.
