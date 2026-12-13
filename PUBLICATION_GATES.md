# Publication gates — BNM / India release v3.0.3 (skills-only)

> **Scope note (3.0.3):** this release is a skills-only plugin bundle. Gates about AWS hosting, OAuth, log retention, MCP Inspector testing and the Revit add-in apply only to a future hosted connector and are out of scope for this submission.

**Status: NOT CLEARED FOR PUBLIC DIRECTORY SUBMISSION OR REMOTE PRODUCTION.** The public package identity, contact and India hosting design have been populated. That does not establish legal identity, ownership, a live support operation, a deployed host or legal clearance.

## Completed in package

- [x] Public publisher label is BNM only; no personal name is included in package metadata.
- [x] Public contact number supplied: +91 98006 01411.
- [x] Primary intended jurisdiction: India.
- [x] Proposed AWS reference region: Mumbai `ap-south-1`.
- [x] Proposed stateless content handling and 30-day metadata-only log retention documented.
- [x] QS ranking table removed; official-source workflow retained.
- [x] Third-party notices, non-affiliation language and scoped licences included.

## Still required before directory submission / remote launch

- [ ] BNM confirms it controls the public label, source material and rights to license each original component; remove/clear any institutional, employer, client or third-party material.
- [ ] Verify that +91 98006 01411 is active, controlled by BNM and monitored for support, privacy and security reports.
- [ ] Provide the actual legal operator identity privately to Anthropic, cloud providers, payment/tax authorities or contracting parties if required; BNM is not represented as an incorporated entity.
- [ ] Provide a postal/business address if required by the directory, consumer law or business model; none has been supplied.
- [ ] Publish `PRIVACY.md`, `TERMS_OF_USE_TEMPLATE.md` (after legal review) and `SECURITY.md` on a BNM-controlled HTTPS URL. No public policy URL has been supplied.
- [ ] Provision AWS resources in `ap-south-1`; verify every AWS subservice, support access, backup, DNS/CDN/WAF, telemetry and identity processing location.
- [ ] Implement and test MCP-compatible OAuth 2.1/OIDC authorisation, per-user scopes, token expiry/revocation, protected-resource metadata and issuer/audience verification. Cognito/ALB configuration alone is not accepted as proof that MCP authorisation is complete.
- [ ] Enforce the 30-day metadata-only security log retention and prove no tool request/response payloads or credentials are logged.
- [ ] Complete processor/subprocessor and international-transfer register.
- [ ] Review India IT Act/SPDI transition and the DPDP Act/Rules staged commencement; have Indian counsel verify exact provisions and effective dates before operation and again before May 2027.
- [ ] Obtain Autodesk developer/API terms confirmation for the actual Revit add-in distribution model and compile/test against the exact Revit version.
- [ ] Complete trademark search for the Academy name, logo and target markets.
- [ ] Run live MCP Inspector tests with valid, invalid, expired and revoked tokens; verify failure modes, rate limits and logs.
- [x] GitHub repository created for the skills-only bundle.
- [ ] Scan for secrets, tag the release and confirm repository control.
- [ ] Confirm current Anthropic Directory policy and terms and submit for review; no approval is implied.
- [ ] Obtain legal review for India and each additional country actively served.

## Local test conditions

Local stdio testing with synthetic, non-confidential data may proceed after review of the licences and notices. Do not publish a remote endpoint, accept personal/student/client data or claim compliance certification until the applicable gates are closed.
