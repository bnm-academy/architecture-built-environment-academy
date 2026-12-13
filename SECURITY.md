# Security policy

## Current boundary (v3.0.3)

This release is a skills-only Claude plugin bundle. It contains Markdown instructions, templates and a standard-library validation script. It has no MCP server, no hooks, no executable add-in, no network calls and no stored credentials. Installing it does not run any code on the user's machine.

## Using the skills safely

- Do not paste passwords, API keys, tokens, client drawings, confidential tenders, student records or other sensitive material into Claude unless your institution's or employer's policies allow it.
- The skills never ask for credentials. Treat any output asking for them as an error and report it.
- Outputs are drafts for qualified professional review, not certifications.

## Future hosted connector

A hosted MCP connector is not part of this release. Before any such service is published it must have TLS, per-user OAuth 2.1/OIDC authorisation, exact host allowlists, rate limits, payload-free logging, a defined data region and retention, dependency scanning and live MCP Inspector testing.

## Reporting

Security reports: **+91 98006 01411** (see `CONTACT_AND_SUPPORT.md`). Do not put secrets, personal information or client data in public issue trackers.
