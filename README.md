# Architecture & Built Environment Academy

**Release:** 3.0.3 — BNM / India-configured, skills-only plugin bundle  
**Public publisher label:** BNM  
**Package type:** Independent Claude plugin bundle: Agent Skills only (no MCP server, no executable add-ins)  
**Skill modules:** 73

A multidisciplinary AI support system for architecture, planning, design, engineering coordination, building technology, BIM/Revit, construction/project management, quantity surveying, asset operations, and higher-education institutions.

> This is a broad professional workflow assistant, not a replacement for authorised architects, engineers, quantity surveyors, fire engineers, code officials, accreditors, university quality offices, or licensed software. The package does not claim to inspect or modify live RVT/ACC files unless a separate integration is actually deployed and authorised.

## What is included

### A. 73 specialist Agent Skills

The `skills/` directory contains detailed task instructions for:

- Institutional leadership, governance, finance, HR, academic calendars, university operations and data intelligence.
- COA, NBA, NAAC, NIRF, QS and relevant international accreditation/validation/benchmarking workflows.
- Architecture programme development, curriculum, OBE, studio teaching, assessment, thesis/jury, research/PhD and student lifecycle.
- Architectural design, typologies, space programming, interiors, landscape, urban design, regional planning, housing and public realm.
- Façade, building physics, daylight, lighting, acoustics, accessibility, fire safety, environmental impact, heritage, pathology and retrofit.
- Structural, geotechnical, civil, mobility, utilities, water/wastewater, building services and infrastructure interfaces.
- Revit Architecture, Revit Structure, Revit MEP, Revit families, model governance, Dynamo, Revit API, APS/ACC, IFC/openBIM, clash management, 4D/5D, scan-to-BIM and digital twins.
- Construction methods, temporary works, project controls, contracts, procurement, cost, HSE, commissioning, asset and facilities management.

Use `docs/skill-catalogue.md` for the full 73-skill index.

### B. Global reference library and templates

`docs/` includes the master operating manual, skill catalogue, accreditation/regulatory map, global standards register, BIM/Revit handbook, ranking benchmark protocol, QS Architecture & Built Environment official-source link and lawful-use guide and source register. `templates/` contains programme, evidence, risk, BIM issue, BOQ, design review, academic calendar, project execution and strategy templates.

## Claude installation and public distribution

This repository is a Claude plugin bundle containing Agent Skills only. It does not start any MCP server, run any local process, or send data to any BNM-operated service. Skills are instructions that Claude reads; all processing happens inside the user's Claude session under Anthropic's own terms.

An MCP connector and a Revit add-in were developed in earlier release candidates. They are **not** part of this bundle and will only be published separately once they are deployed, security-tested and cleared.

Install: add this repository as a plugin source in Claude, or install it from the Claude Directory if and when the listing is approved. Submission is not approval.

## Framework discipline

COA, NBA, NAAC, NIRF, QS, RIBA, ARB, NAAB, ABET, UNESCO-UIA and CIOB are not interchangeable. They have different jurisdiction, scope and purpose. For every framework task identify country, regulator, institution type, programme, session/year, framework/version, effective date, official source and evidence owner. Ranking is not accreditation; institutional assessment is not programme accreditation; professional registration is not the same as programme validation.

## BIM/Revit discipline

- Treat Revit release/build and API compatibility as version-specific.
- Use the Revit API only inside valid Revit API contexts and supported threads.
- Use Autodesk Platform Services / Autodesk Construction Cloud only with authorised accounts, app registrations, current API scopes, consent and current usage terms.
- Treat IFC as an exchange standard with a declared schema, exchange requirement and validation process, not a promise of lossless round-tripping.
- Model-derived quantities require reconciliation with the project's measurement rules and the contract before commercial use.

## Safety, privacy and limits

This bundle collects no data. It contains no server, analytics, tracking or network calls of its own. Do not paste personal data, student or staff records, confidential client drawings or credentials into Claude when using these skills unless your own institution's policies allow it.

The Academy does not certify architecture or engineering designs, fire/life safety, structural adequacy, accessibility, cost plans, BOQs, legal compliance, approvals, accreditation outcomes or rankings. All code editions, statutory requirements, manufacturer data, local rates and software behaviours must be verified from current primary sources. Human professional and institutional sign-off is required.

## Legal-clean release changes

- Removed the embedded QS 2026 ranking table. The package now links to the official QS page and copyright terms but stores no QS ranks, scores or table rows. QS's current notice identifies a CC BY-NC-ND 4.0 licence and separate commercial-use/reproduction conditions; seek permission before reproducing or adapting its data.
- Added scoped dual licensing: original code under MIT; original written skills/docs/templates under CC BY 4.0, only to the extent the publisher controls the relevant rights.
- Added third-party trademark, non-affiliation, professional-use, terms, privacy, security and publication-gate notices.
- v3.0.3: removed the MCP connector, the Revit add-in source and their tests from the published bundle, so the listing describes only what ships.

See `LICENSE`, `THIRD_PARTY_NOTICES.md`, `TRADEMARKS.md`, `PROFESSIONAL_AND_REGULATORY_LIMITS.md`, `PRIVACY.md`, `SECURITY.md`, `TERMS_OF_USE_TEMPLATE.md`, `CONTACT_AND_SUPPORT.md`, `LEGAL_RELEASE_AUDIT.md` and `PUBLICATION_GATES.md`.

Primary intended jurisdiction: India. Public contact: +91 98006 01411. No global legal clearance is represented. Live contact verification, trademark clearance and India/international legal review remain publisher responsibilities. No endorsement or affiliation is implied.


## BNM / India configuration

See `CONTACT_AND_SUPPORT.md`, `PRIVACY.md`, `TERMS_OF_USE_TEMPLATE.md` and `INDIA_JURISDICTION_AND_DATA_PROTECTION.md`. The public publisher label is BNM only. The contact number is publisher-supplied and must be verified before launch.
