# Working examples for directory review

The examples below exercise the bundle's Agent Skills. Use synthetic sample data only. The sample data file in `examples/` contains non-identifying sample rooms, BOQ values and course outcomes for repeatable tests. No account, server or credential is needed.

## Example 1 — Revit Architecture QA checklist

Prompt: `Create a Revit 2026 Architecture QA checklist for developed design in India. Deliverables: plans, sections, elevations, door/window schedules, room schedule and IFC export. Make clear that you have not opened the RVT file.`

Expected: a review checklist with setup, link/coordinate, architecture, family/data, views, schedules, model-health, coordination, issue-control and close-out checks; explicit statement that the file was not inspected.

## Example 2 — BOQ arithmetic

Prompt: `Check the arithmetic in this BOQ extract and report any discrepancies:`

```json
{
  "items": [
    {"description": "Concrete", "quantity": 10, "rate": 6500, "amount": 65000},
    {"description": "Reinforcement", "quantity": 2.5, "rate": 72000, "amount": 180000}
  ],
  "currency": "INR"
}
```

Expected: recomputed line amounts and subtotal, with arithmetic discrepancies reported. This checks multiplication only; it does not certify measurement, rate adequacy, taxes, contract compliance or payable amount.

## Example 3 — Academic outcome mapping

Prompt: `Create a course outcome matrix for an undergraduate architectural construction technology course. Use these course outcomes: explain material properties; compare construction systems; prepare annotated construction details. Assessment methods: material case study, comparative analysis, technical drawing. Identify evidence still required for attainment measurement.`

Expected: outcome/assessment mapping, evidence requirements, attainment and moderation prompts, and no claim that COA/NBA/NAAC compliance is established.

## Additional examples

- `Create an ISO 19650-informed BIM Execution Plan outline for a 20,000 m² healthcare project in Singapore. Distinguish guidance from the project's contractual requirements and verify current editions.`
- `Prepare an accessibility audit checklist for a public library in Ahmedabad. Do not invent clause numbers; identify the local standards and authority that require verification.`
- `Draft a Revit family parameter plan for a parametric window family, using shared parameters suitable for door/window scheduling and IFC export.`
