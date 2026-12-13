# Legal and release hygiene audit — v3.0.2

**Audit type:** Package-level desk review and source-code hygiene changes.
**Date:** 13 December 2026.
**3.0.3 update:** the published bundle is now skills-only. The MCP connector, Revit add-in and their tests were removed, so connector hosting, OAuth and Autodesk API distribution findings below no longer apply to this release.

**Result:** BNM public label, India jurisdiction preference, contact number and proposed AWS Mumbai deployment design added. Known package-level issues mitigated; global legal clearance not granted.

## Changes made in this release

1. Removed the copied QS Architecture & Built Environment ranking table (51 institution rows) and replaced it with an official-source link and a lawful use workflow. QS's live notices identify ranking data under CC BY-NC-ND 4.0 and separately address copying and commercial use. No QS table, score, rank, graphic or dataset is distributed in this release. The official QS notice says ranking data is licensed CC BY-NC-ND 4.0 and directs commercial reproduction/adaptation enquiries to QS.
2. Replaced the blanket MIT licence assertion with a scoped dual-licence notice: MIT for original code and CC BY 4.0 for original written materials, only to the extent the publisher controls relevant rights. Third-party marks/data/standards/software are excluded.
3. Added third-party notices, trademark/non-affiliation wording, professional and regulatory boundaries, end-user terms template, privacy draft, support/contact completion requirements and publication gates.
4. Added MCP tool titles and explicit read-only, non-destructive, idempotent and closed-world annotations.
5. Made remote HTTP mode fail-closed unless an authenticated gateway is explicitly confirmed and exact allowed hostnames are supplied. This flag is an acknowledgement, not an authentication implementation.
6. Changed the sample Revit add-in to export aggregate counts only. It no longer exports document/project title, element-level names or IDs, sheet numbers, view names or warning descriptions.
7. Added three concrete working examples and updated version references to 3.0.1.

## Matters not capable of being completed from this workspace

- No legal identity, business address, contact email, privacy/security email or monitored support process was provided. These are not invented; publication remains blocked.
- No cloud host, data centre/region, authentication gateway, proxy, log retention setting or data-deletion arrangement was selected. The privacy notice cannot be treated as final until this exists.
- No worldwide trademark search or legal clearance for the product name was performed.
- No independent title/ownership audit can verify whether every original file contains material owned by the publisher or whether any user-provided, institutional, employer or client material needs permission. The publisher must confirm.
- No counsel has reviewed end-user terms, privacy, liability, consumer protection, accessibility, export, tax or sector-specific duties in all target markets.
- No public GitHub repository or domain was created; no cloud MCP endpoint was deployed; no OAuth provider was configured; no Anthropic Directory submission or approval was completed.
- The Revit sample was not compiled against Autodesk assemblies here. Autodesk API/developer terms must be applied to the exact distribution model.

## Legal reference points checked

- Anthropic Software Directory Policy (27 October 2026): <https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy>. It requires IP compliance, data minimisation, privacy disclosures, verified contact/support, documentation, at least three working examples, applicable MCP tool annotations and secure transport expectations.
- Anthropic plugin directory announcement: <https://claude.com/resources/articles/build-plugins-for-claude>. A plugin/connector submission is reviewed by Anthropic; submission is not approval.
- QS Data Copyright: <https://www.topuniversities.com/data-copyright> and Terms: <https://www.topuniversities.com/terms-conditions>.
- Autodesk Terms and APS Developer Terms: <https://www.autodesk.com/company/terms-of-use/en/offering-types-and-benefits> and <https://www.autodesk.com/company/legal-notices-trademarks/terms-of-service-autodesk360-web-services/forge-platform-web-services-api-terms-of-service>.
- MCP authorization specification: <https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization>.
- India Copyright Act, 1957, Section 2(d)(vi) (computer-generated works): <https://copyright.gov.in/Copyright_Act_1957/chapter_i.html>. This India-specific rule does not resolve worldwide ownership or third-party rights.

## Release conclusion

This is a better-scoped, lower-risk release candidate for local testing and for further legal/technical review. It is **not** a warranty of legality, a worldwide legal clearance, a trademark opinion, a privacy compliance certification, a professional approval or an Anthropic/Autodesk authorization. Do not publish the remote connector or claim official directory eligibility until all `PUBLICATION_GATES.md` items that apply are closed.


## BNM / India configuration added in v3.0.2

- Public publisher label set to **BNM** only. Personal-name references were removed from package metadata and licence attribution. BNM is not represented as an incorporated entity; the actual legal operator must be privately disclosed where platforms, contracts or law require it.
- Public support/privacy/security contact set to **+91 98006 01411**, as supplied by the publisher. It has not been independently called or verified; BNM must test and monitor it before listing.
- Primary intended jurisdiction set to **India**. An India legal and data-protection note was added, including the staged commencement of the DPDP Act and Rules as at 13 December 2026.
- AWS Mumbai (`ap-south-1`) selected as the reference hosting architecture. This is not a provisioned AWS deployment. The plan uses ECS Fargate, Cognito/OIDC and a separate MCP-compatible OAuth authorisation layer.
- Proposed retention: no application-level persistence of tool payloads; metadata-only security logs for 30 days. These settings must be implemented and verified in the actual cloud environment.

## Remaining matters

The phone number and ownership of the BNM public label have not been independently verified. No registered address or public privacy-policy URL was provided. AWS account/domain/resources and OAuth infrastructure have not been provisioned. No Autodesk commercial API permission or build verification has been obtained. No Indian counsel has reviewed the final terms. No international legal review, trademark clearance or Anthropic directory approval has been completed.
