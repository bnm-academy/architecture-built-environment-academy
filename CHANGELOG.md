# Changelog

## 3.0.3 — Skills-only directory bundle (13 December 2026)

- Published as a skills-only plugin: the connector, the Revit add-in starter and their tests are no longer part of this bundle, because the connector had not been deployed or tested and a listing must describe only what ships.
- Removed connector-only documents and every file that is not Markdown, JSON or an image, to meet the Claude Directory's rules for publishers that are not Verified organisations. Templates are now Markdown tables.
- Rewrote the privacy and security notices for a plugin that collects no data and runs no code.
- Removed web addresses from the plugin text; sources are named instead.
- Added a plugin icon and listing links.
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
