# India jurisdiction and data-protection implementation note

**Public publisher label:** BNM  
**Primary intended jurisdiction:** India  
**Prepared:** 13 December 2026  
**Release:** 3.0.3

> **Scope note (3.0.3):** the published bundle is skills-only and collects no data. Sections below on hosting and processing apply only if a hosted connector is launched later.

This is an implementation note for the Academy. It is not legal advice. Counsel should verify the current Gazette, amendments, commencement dates, state-specific requirements and service-specific obligations immediately before launch.

## 1. India legal framework to assess

Depending on the actual operator, business model, data types and processing role, the legal review should assess:

- Digital Personal Data Protection Act, 2023 (DPDP Act) and Digital Personal Data Protection Rules, 2025, including phased commencement;
- Information Technology Act, 2000 and the Information Technology (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules, 2011, to the extent applicable during the transition and to the actual data processed;
- applicable consumer-protection, contract, intellectual-property, cyber-security, tax and professional-practice requirements;
- contractual/institutional requirements where a university, employer, client or other organisation supplies personal or confidential information.

## 2. Phased DPDP commencement — checked 13 December 2026

The commencement notification G.S.R. 843(E), dated 13 November 2025, phases the DPDP Act provisions. It brings selected institutional and administrative provisions into force immediately, schedules section 6(9) and section 27(1)(d) after one year, and schedules the main processing obligations and most individual rights (including sections 3–5, 6(1)–(8), 6(10), 7–17 and related provisions) eighteen months after publication, i.e. May 2027 under the notification.

The DPDP Rules, 2025, G.S.R. 846(E), also have staged commencement: Rules 1, 2 and 17–21 immediately; Rule 4 after one year; and Rules 3, 5–16, 22 and 23 after eighteen months from publication. The Ministry's official listing identifies the Rules publication date as 14 November 2025. Re-check the official Gazette and any corrigendum when calculating each exact commencement date.

As at 13 December 2026, do not describe all DPDP substantive processing duties and rights as already fully commenced. Equally, do not defer privacy-by-design work: build the controls now so they are operational before the remaining provisions commence. Rule 4's one-year commencement milestone has passed by this date, subject to confirmation of the applicable publication date and official text.

## 3. Data minimisation and education-sector risk

The Academy is not an SIS/LMS or student-record platform. Do not process identifiable student or staff records by default. Do not accept children's data, health/disability information, disciplinary records, credentials or client-confidential BIM/project material through this plugin or any future connector. Use synthetic, anonymised or aggregate data. If an institution asks to process identifiable data, first determine whether BNM is a processor acting on documented institutional instructions or a data fiduciary determining its own purposes and means, and execute the appropriate agreement and safeguards.

## 4. Data location

The proposed application hosting region is AWS Mumbai (`ap-south-1`). The choice is a risk-management and operational preference, not a legal assertion that all data classes are subject to a universal India-only storage rule. Section 16 of the DPDP Act deals with transfer of personal data outside India and allows the Central Government to restrict transfers to specified countries/territories, with other laws capable of imposing stricter requirements. The operator must assess actual transfers, vendor access and applicable sectoral/contractual requirements.

## 5. Professional domain constraints

The Academy must not hold itself out as a registered architectural practice, statutory building authority, accredited university or professional licensing body. It must not sign, seal, certify or issue statutory design approvals. Indian architectural practice and professional titles must be used consistently with the Architects Act, 1972 and applicable COA requirements; engineering and construction approvals must be handled by appropriately competent/authorised professionals under applicable local law.

## 6. Official references

- DPDP Act, 2023: https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf
- Commencement notification G.S.R. 843(E): https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf
- DPDP Rules, 2025 and phased commencement: https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf
- MeitY official DPDP Rules page: https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa
- IT Act, 2000: https://www.indiacode.nic.in/bitstream/123456789/13116/1/it_act_2000_updated.pdf
- SPDI Rules, 2011: https://meity.gov.in/sites/upload_files/dit/files/GSR313E_10511%281%29.pdf
- Architects Act, 1972: https://www.indiacode.nic.in/handle/123456789/1548

**Do not rely on this note as a complete legal register.**
