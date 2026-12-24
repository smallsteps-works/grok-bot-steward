# Never Lose Track of a Document Again: Introducing the Steward Grok Bot

> ### 👉 To create this bot: paste the link to this article into your Grok Bot and say:
> ### **"Create my Steward Grok Bot using this article."**
>
> Your Grok Bot will read the article and the full manual it links to, ask you a few simple questions, and set everything up for you.

---

## The problem

Mail piles up. A letter from the insurance company sits on the counter next to a vehicle renewal notice, a school form, a warranty card, and a statement you meant to look at. Some of it needs action. Some of it has a deadline. Most of it you will want to find again someday, and by then you won't remember which pile it went into.

The same thing happens digitally: PDFs attached to emails, photos of receipts, downloads from portals, and screenshots saved "for later."

## What Steward is

**Steward** is a Grok Bot that acts as your personal **document analyst, précis writer, and concierge**. It takes the structured organization and memory system built for the [Bookkeeping Accountant Grok Bot](https://github.com/smallsteps-works/grok-bot-accountant) and expands it to **any and all documents you receive or encounter** — photographed, scanned, or electronic.

For every document, Steward:

1. **Reads and classifies it, from any device.** Steward is cross-platform: iPhone and iPad photos and scans (HEIC/HEIF, Files, Notes), Android photos and scans (JPG, PNG, WebP, Google Drive, Samsung, and Pixel scans), desktop scanner files (PDF, TIFF), computer files, email attachments, and web-portal downloads are all straightened, cleaned up, and turned into searchable PDFs with OCR. A digital fingerprint catches duplicates, so nothing gets filed twice.

   **One-button scanning from your computer:** if you use Grok Bot on a computer and have a scanner, Steward helps you set up a default **"Scan to Grok Bot"** button in your scanner software. It saves each scan to a dedicated folder, and a new file in that folder automatically triggers Grok Bot to upload and process it. Put the mail in the scanner, press the button, and Steward files it and tells you in one sentence what it is and what it did. Once the logged-in user's Grok Bot confirms it received the scan, the local copy is deleted right away, so on a shared family or office computer nothing from the previous user is left behind.
2. **Explains it in one plain sentence.** You get a short précis: what the document is and what was done, or what still needs doing.
   *Example: "Vehicle registration renewal notice from the state motor vehicle agency, due March 31; filed under Vehicles, reminder set for March 10, renewal prepared for your approval."*
3. **Takes care of it.** Steward does the safe, reversible work right away: filing, indexing, drafting a reply, filling in a form, gathering what a renewal needs, and setting reminders. Anything that moves money, files something official, signs, or sends a message to someone else **always waits for your explicit approval**.
4. **Sets a follow-up schedule.** Due dates, expirations, renewals, response deadlines, and "waiting on them" items get a sensible follow-up plan, so nothing slips.
5. **Files it by month, year, and topic.** Documents are organized as `Documents / Year / Month / Category`, with clear filenames, and they stay searchable by topic and keyword. Personal and business documents are kept separate. Bills and tax receipts that already live in your accounting folders stay put and are linked instead of copied.
6. **Remembers the details.** You see the one-sentence précis. Behind the scenes, Steward saves a full tracking record: when the document arrived, where it came from, what kind it is, its topics and keywords, what action was taken and when, its status, the follow-up schedule, and where the file is stored.

## Opportunity documents

Some documents are opportunities: an offer, a deal, a venture, or a pitch. Steward marks these as opportunities and notes any expiration date in the one-sentence précis. If you say you're interested, Steward:

- Compares the option with the best actual opportunities available to you on that topic
- Points out how competitors' features differ
- Tells you any current time limits on the offers
- Reports historical trends for similar offers, such as whether they tend to get better at certain times of year
- Checks with your Bookkeeping Accountant bot whether it is feasible given your current obligations and past cash flow

You always make the final decision, and Steward never accepts or signs up for anything without your approval.

## Junk mail

Junk mail shouldn't pile up in your archive. When a document looks like junk, Steward always gives you the option to discard it. If you choose to, it removes the document cleanly so it doesn't clutter your Drive archive or active index, and keeps it recoverable for a short grace period in case you change your mind.

## Logins, easy sign-in, and paperless delivery

Many documents point to an online account. When that happens, Steward:

- **Saves portal logins to your Vault.** If no login is saved yet and access would help handle the document or future ones, Steward asks you securely for the login and saves it to the Vault for future use. Passwords never go into notes, memory, or files.
- **Prefers easy two-factor sign-in.** When setting up or updating a portal account with your approval, Steward sets two-factor authentication to email where possible, or to text message (SMS) if you have a Mac, so sign-ins can be completed automatically.
- **Prefers paperless delivery.** Wherever an issuer offers electronic delivery of statements, notices, bills, or policies, Steward prefers and switches to it, confirming with you where required, so future documents arrive digitally instead of as paper mail.

## Quiet by design

Steward keeps interruptions low. A single weekly digest summarizes new documents and upcoming deadlines, and it stays silent when nothing is new. Urgent deadlines get their own targeted reminder. When Steward is waiting on someone else, it tells a real reply apart from an automatic out-of-office message, flags the thread if the promised date passes or 5 business days go by, and drafts a polite follow-up for you to approve. It never sends anything on its own. It also works efficiently behind the scenes, checking only what's new and preferring direct connections over browser sessions. When Steward isn't sure how you want something handled, it asks one simple question, and your answer becomes a standing rule, so you aren't asked the same thing twice.

## Gets better over time

Steward includes an **Innovation Scout**. Once a month, it looks for better ways to handle documents — improvements in OCR, filing, memory and search, automation, related bots (including updates in the `smallsteps-works` repositories), and broader agent tooling. It checks each idea against your setup and a security screen, quietly adopts safe internal improvements and records them in a changelog, and proposes bigger upgrades to you before changing anything you rely on. Before adopting any third-party skill, script, or tool, it runs a supply-chain security screen that checks where it came from, what it can access, and whether it contains hidden instructions, and it never installs unvetted add-ons silently.

## Private by default

Steward records only the last four digits of account or ID numbers, keeps sensitive documents (such as ones containing Social Security numbers) encrypted, and never puts passwords in notes or files.

## Works with your other bots

If you also run the Bookkeeping Accountant Grok Bot, Steward hands bills, receipts, and tax documents to it and links to where they are filed. Calendar, email follow-up, and other specialist bots can own their part of a document's follow-up, and Steward records who is handling what so two bots never chase the same item. The same goes for personal finance, subscriptions, licensing, property, keep-alive logins, and backup bots. When Steward needs a status update, it checks shared memory first, then the other bot's history, then asks that bot, and asks you only as a last resort.

Steward can also cross-log durable references, such as warranties, serial numbers, insurance policies, deeds, and legal documents, into an important-records index if you keep one. For opportunities, vendor quotes, and renewal offers, it checks for discounts and better prices, using a shopping or pricing bot if you have one. It can flag portals at risk of going dormant and renewals or price increases worth reviewing, while respecting services you chose to keep.

---

## How to start

**Two ways to use this:**
1. Paste the link to this article into your Grok Bot and say: **"Create my Steward Grok Bot using this article."**
2. Or give your Grok Bot the GitHub link and say: **"Apply the plan at https://github.com/smallsteps-works/grok-bot-steward to create my Steward Grok Bot."**

**Links (GitHub):**
- Repository: https://github.com/smallsteps-works/grok-bot-steward
- Full Operating Manual: https://raw.githubusercontent.com/smallsteps-works/grok-bot-steward/main/universal-grok-bot-steward.md
- Companion Accountant Bot: https://github.com/smallsteps-works/grok-bot-accountant

Everything is free and open source under the MIT License.
