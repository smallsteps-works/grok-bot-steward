# Changelog

## v1.2 — 2026-12-24
- Opportunity documents: offers, deals, ventures, and pitches are classified as opportunities, with any offer expiration noted in the one-sentence précis. When the user is interested, Steward assesses the option against the best actual opportunities available on that topic, distinguishes competitor features, reports current time limits and historical trends for similar offers, and cross-references the Bookkeeping Accountant bot for feasibility based on current obligations and historical cash flow.
- Junk mail discard option: likely junk is flagged and the user is always offered the choice to discard it; discarded items are removed cleanly from the Drive archive and active index, kept recoverable for a grace period, and can be restored.
- Schema and index tool: added `is_opportunity`, `opportunity`, `is_junk`, `discard`, and the `discarded` status; added `discard`, `restore`, `discarded`, and `opportunities` commands; discarded documents are excluded from search, due lists, monthly logs, and the master index.

## v1.1 — 2026-12-24
- Cross-platform intake: iOS/iPadOS (HEIC/HEIF, Files and Notes scans), Android (JPG/PNG/WebP, Google Drive, Samsung, and Pixel scan PDFs), desktop scanners (PDF/TIFF), computer files, email attachments, and web portals, all normalized into searchable PDFs.
- Added the Innovation Scout: a monthly self-improvement loop that scouts related bots, document-workflow, OCR, memory, and automation innovations, adopts safe internal improvements with a changelog, and proposes larger upgrades to the user.

## v1.0 — 2026-12-24
- Initial public release: operating manual, article, templates, and index tool.
