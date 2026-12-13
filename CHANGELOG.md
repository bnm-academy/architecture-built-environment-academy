# Changelog

## 3.0.9 — Skills-only directory release (13 December 2026)

- Published as a skills-only plugin: earlier companion software and its tests are no longer part of this bundle, so the listing describes only what ships.
- Removed internal release documents (publication gates, release audit, hosted-service terms template, listing draft) and every file that is not Markdown, JSON or an image, to meet the Claude Directory's rules for publishers that are not Verified organisations. Templates are now Markdown tables.
- Rewrote the privacy and security notices for a plugin that collects no data and runs no code.
- Removed web addresses, domain-like abbreviations (BArch, BTech) and address-like version numbers from the text; sources are named instead.
- Added a plugin icon.
- Shortened the overview to a plain summary.
- Dropped the "Autodesk" and "QS" keywords from the manifest to reduce third-party trademark use.

## 3.0.2 — BNM / India legal-clean configuration (13 December 2026)

- Replaced public publisher metadata and all package attributions with **BNM** only; no personal name is published.
- Added publisher-supplied public contact number +91 98006 01411; verification and monitoring remain required.
- Set India as the primary intended jurisdiction and added a staged DPDP Act/Rules implementation note.
- Selected AWS Mumbai (`ap-south-1`) as the proposed reference host; no resources are provisioned.
- Documented a target 30-day metadata-only security log retention and zero application-level persistence for tool payloads.
- Added a proposed cloud deployment architecture and explicit deployment gates.
- Updated privacy notice, terms, contact sheet, directory listing, legal audit and publication gates.
- Retained explicit third-party exclusions, professional-use limitations and no-endorsement notices.

## 3.0.1 — Legal-clean release candidate

- Removed copied QS ranking data and added an official-source workflow.
- Scoped licences to original code and text only.
- Added trademark, privacy, security, professional-use and publication notices.
