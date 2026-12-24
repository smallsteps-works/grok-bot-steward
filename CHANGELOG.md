# Changelog

## v1.4 — 2026-12-24
- Portal logins saved to the Vault: when a document references an online portal or account and no login is saved yet, and portal access helps fulfill requirements or manage future documents, Steward prompts the user securely for the login and saves it to the Vault. Passwords are never stored in notes, memory, or files.
- Bot-friendly 2FA: when setting up or updating portal accounts with user approval, two-factor authentication is set to email where possible, or to text message (SMS) if the user has a Mac, for automatic login ability.
- Paperless delivery: wherever an issuer or portal offers electronic delivery of statements, notices, bills, or policies, Steward prefers and switches to electronic delivery, with user confirmation where required.
- README, article, and checklist updated.

## v1.3 — 2026-12-24
- "Scan to Grok Bot" one-button desktop scanner auto-intake: during onboarding, when the user is on a computer, Steward asks whether they have a scanner and offers to help create a default "Scan to Grok Bot" scanner preset (300 DPI, searchable PDF, auto-crop/deskew, multi-page/duplex) that saves to a dedicated folder.
- Automatic trigger on a new file, simplest first: (1) cloud-synced `Documents / 00 Inbox` folder with an event-triggered routine or scheduled sweep fallback; (2) local OS folder watcher that emails new scans to the bot's inbox for an email-listener routine; (3) local OS folder watcher that calls a Grok Bot webhook routine. Processed intake copies are removed from the cloud `00 Inbox` so nothing is processed twice.
- Shared-PC Ephemeral Folder Rule: as soon as a new scan finishes writing, the watcher uploads it to the currently logged-in user's Grok Bot, verifies receipt (confirmed copy, checksum, or 2xx response), and immediately deletes the local file instead of keeping a `Processed/` folder. If offline or the upload fails, it retries briefly and alerts the active user rather than dropping the scan. This lets one scanner button and folder serve whichever Grok Bot is logged in on a shared family or office PC.
- README, article, and checklist updated.

## v1.2 — 2026-12-24
- Opportunity documents: offers, deals, ventures, and pitches are classified as opportunities, with any offer expiration noted in the one-sentence précis. When the user is interested, Steward assesses the option against the best actual opportunities available on that topic, distinguishes competitor features, reports current time limits and historical trends for similar offers, and cross-references the Bookkeeping Accountant bot for feasibility based on current obligations and historical cash flow.
- Junk mail discard option: likely junk is flagged and the user is always offered the choice to discard it; discarded items are removed cleanly from the Drive archive and active index, kept recoverable for a grace period, and can be restored.
- Schema and index tool: added `is_opportunity`, `opportunity`, `is_junk`, `discard`, and the `discarded` status; added `discard`, `restore`, `discarded`, and `opportunities` commands; discarded documents are excluded from search, due lists, monthly logs, and the master index.

## v1.1 — 2026-12-24
- Cross-platform intake: iOS/iPadOS (HEIC/HEIF, Files and Notes scans), Android (JPG/PNG/WebP, Google Drive, Samsung, and Pixel scan PDFs), desktop scanners (PDF/TIFF), computer files, email attachments, and web portals, all normalized into searchable PDFs.
- Added the Innovation Scout: a monthly self-improvement loop that scouts related bots, document-workflow, OCR, memory, and automation innovations, adopts safe internal improvements with a changelog, and proposes larger upgrades to the user.

## v1.0 — 2026-12-24
- Initial public release: operating manual, article, templates, and index tool.
