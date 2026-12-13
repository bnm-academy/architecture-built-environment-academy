# Changelog

## 3.0.3 — Skills-only directory bundle (13 December 2026)

- Removed the MCP connector (`connector/`, `.mcp.json`), the Revit add-in starter and the connector tests from the published bundle. The connector was never deployed or live-tested, and a bundle must only describe what actually ships.
- Removed connector-only documents (`CONNECTOR_LISTING.md`, `HOSTING_AND_DATA_RESIDENCY.md`, connector deployment and architecture docs).
- Rewrote `PRIVACY.md` for a skills-only bundle that collects no data.
- Updated README, directory listing, examples, licence scope, notices, validator and CI to match.
- Removed `scripts/validate_package.py`, the CI workflow and `LICENSE-CODE-MIT.md`: the Claude Directory does not accept scripts from non-Verified publishers, so the bundle now ships no code.
- Added a plugin icon.
- Converted the 16 CSV templates in `templates/` to Markdown tables; the Claude Directory accepts only Markdown, text, JSON, YAML and images from non-Verified publishers.
- Dropped the "Autodesk" and "QS" keywords from the manifest to reduce third-party trademark use.

## 3.0.2 — BNM / India legal-clean configuration (13 December 2026)

- Replaced public publisher metadata and all package attributions with **BNM** only; no personal name is published.
- Added publisher-supplied public contact number +91 98006 01411; verification and monitoring remain required.
- Set India as the primary intended jurisdiction and added a staged DPDP Act/Rules implementation note.
- Selected AWS Mumbai (`ap-south-1`) as the proposed reference host; no resources are provisioned.
- Documented a target 30-day metadata-only security log retention and zero application-level persistence for tool payloads.
- Added AWS ECS Fargate/Cognito/MCP OAuth deployment architecture and explicit deployment gates.
- Updated privacy notice, terms, contact sheet, directory listing, legal audit and publication gates.
- Retained explicit third-party exclusions, professional-use limitations and no-endorsement notices.

## 3.0.1 — Legal-clean release candidate

- Removed copied QS ranking data and added an official-source workflow.
- Scoped licences to original code and text only.
- Added trademark, privacy, security, professional-use and publication notices.
