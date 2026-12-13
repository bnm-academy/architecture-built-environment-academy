# BIM, Revit and digital delivery — deep workflow handbook

## 1. Operating principle

BIM is the structured management of information throughout an asset lifecycle. Revit is one authoring platform within a larger information-management process. A correctly modelled object is not necessarily code-compliant, structurally adequate, maintainable, accurately measured, coordinated or authorised for construction.

## 2. Revit Architecture workflow

### A. Project setup and governance
- Confirm Revit release/build, operating environment, office template, project units and measurement conventions.
- Set project north/true north, survey point, project base point, shared coordinates and coordinate exchange method. Record the source survey and control authority.
- Establish levels, grids, scope boxes, browser organisation, worksets, phases, design options, model naming and file segmentation.
- Confirm link protocols, CAD import policy, linked model ownership, path strategy, shared coordinates and reload/issue control.
- Establish a model element authoring matrix: authoring discipline, responsible party, LOIN, phase, model status, use and required properties.

### B. Architectural model authoring
- Site/context: topography or terrain representation, property/context links, contours, access, roads, landscape and site components.
- Primary building: levels, grids, walls, curtain walls, floors, roofs, ceilings, columns, shafts and cores.
- Openings and access: doors, windows, storefronts, stairs, ramps, railings, lifts and accessible routes.
- Spatial data: rooms, room separation, area schemes, areas, zones, occupancy, room data sheets and equipment/FF&E.
- Interior and envelope: finishes, materials, façade systems, partitions, joinery, ceiling elements and detail components.
- Existing/proposed work: phases, phase filters, demolition, temporary works and design options.
- Families: use correct category/template, constraints, reference planes, subcategories, type/instance parameters, shared GUIDs and lightweight geometry.

### C. Documentation and issue
- Standardise plans, elevations, sections, details, callouts, legends, schedules, tags, dimensions, keynote systems and sheets.
- Use view templates, view range, filters, scope boxes, dependent views and annotation standards.
- Check room tags vs schedules, unplaced/unbounded rooms, room-bounding elements, area scheme boundaries, duplicate marks and parameter completeness.
- Review lineweights, scale, hatch/material representation, visibility, linked-model display, phases, detail level and sheet composition.
- Apply revision/clouding rules, suitability/status, author/checker/approver, issue purpose and transmittal.

### D. Model health and collaboration
- Review warnings by severity, repeated cause and ownership; do not delete warnings blindly.
- Identify in-place families, imported CAD, oversized raster/vector content, duplicate types, excessive nested families and unnecessary geometry.
- Protect workshared models with backups, sync protocols, ownership rules, audit, compacting and controlled model upgrades.
- Archive exact issued versions with linked references, export settings and review sign-off.

## 3. Revit Structure workflow

- Set structural grids/levels and coordinate reference with architecture and survey.
- Model columns, beams, braces, foundations, slabs, walls, structural openings and rebar within the agreed model responsibility.
- Check physical/analytical alignment, connectivity, supports, releases, offsets, loads metadata and analytical-model assumptions.
- Coordinate openings, sleeves, façade anchors, plant loads, movement joints, construction sequence and temporary stability.
- Extract schedules only with agreed categories/parameters and verify against structural calculations.
- Structural adequacy and reinforcement are signed off by the responsible structural engineer, not inferred from Revit geometry.

## 4. Revit MEP workflow

- Set system classification, names, zones/spaces, service levels, connector conventions, units and required data.
- Model ducts, pipes, fittings, equipment, terminals, cable trays, conduits, circuits, panels and service clearances.
- Review connectors, flow direction, system assignment, slopes, insulation, pressure/flow parameters, access and replacement routes.
- Coordinate plantrooms, risers, ceiling spaces, fire dampers, penetrations, electrical clearances and maintenance access.
- Validate schedules, circuiting, equipment parameters and IFC/NWC exchange against the information requirement.
- MEP design calculations and regulatory approvals remain with competent discipline engineers.

## 5. Revit families and office content

- Define a family brief: category, host, intended use, LOIN, scheduling, tag, geometry and data requirements.
- Establish reference planes and constraints before creating geometry. Test flexing across intended types and sizes.
- Use shared parameters with stable GUIDs for data that must persist across projects and exchanges.
- Apply type/instance parameters, formulas, reporting parameters, materials, visibility and subcategories deliberately.
- Test nested families, connectors, schedules, tags, export mapping, file size and load performance.
- Maintain approved content libraries with owner, release, Revit-version range, status and retirement policy.

## 6. Dynamo and Revit API automation

- Choose native Revit tools/schedules first; use Dynamo for visual automation and the Revit API for repeatable custom workflows where justified.
- Identify exact Revit release/build, API version, language/runtime and deployment target.
- Keep API calls within valid Revit API entry points and supported threading model. Use ExternalCommand/ExternalApplication or ExternalEvent patterns as required.
- Use transactions correctly; validate inputs; handle nulls, units, exceptions and cancellation; log what changed.
- Separate read-only audits from model-writing commands. Bulk changes require a backup, dry-run, diff, explicit user confirmation and rollback path.
- Test on non-production files and record sample project, expected outputs, API compatibility and known limitations.

## 7. BIM information management and CDE

- Establish owner/appointing-party information needs, project information requirements, asset information needs and exchange requirements as applicable.
- Define level of information need for each deliverable and milestone; avoid using LOD as a substitute for geometry plus alphanumeric and documentation requirements.
- Prepare BEP, roles/responsibility matrix, TIDP/MIDP, naming, classification, CDE states, suitability/status, review/authorisation and security controls.
- Maintain traceability from task team information production to exchange, acceptance, archive and operation.
- Treat ISO 19650 editions and national annexes as version controlled. The ISO/DIS 19650-1:2026 draft is under development and is not a final replacement until formally published.

## 8. openBIM and model exchange

- Specify IFC schema, exchange profile, intended use, mapping and receiving application before export.
- Validate spatial hierarchy, IFC entities, object types, properties, classifications, units, coordinates, materials, quantities and GUID stability.
- Use IDS for machine-readable information requirements where supported; use BCF for model-based issue exchange.
- Test representative files in target software and document mapping loss, unsupported geometry and exporter settings.
- IFC 4.3.2.0 is a published final release; later development must be labelled accurately. Check the current buildingSMART release register before fixing contract requirements.

## 9. 4D, 5D, 6D and digital twin

- 4D: map model objects to WBS/activity IDs, construction zones, sequence, logistics and temporary works.
- 5D: map measured objects to cost codes and BOQ rules; account for scope boundaries, waste, openings, phasing and non-modelled work.
- Asset information: owner-defined IDs, classification, location, maintainable attributes, warranty, O&M, commissioning and spare parts.
- Digital twin: define operational decision/use case first, then link verified BIM/asset data, BMS/IoT telemetry, maintenance systems, analytics and governance.
- Never infer payment quantities, operational conditions or digital twin maturity from visual model appearance alone.

## 10. Autodesk Construction Cloud / APS architecture

A future cloud integration can use authorised Autodesk Platform Services and Construction Cloud APIs for data management, model derivative/metadata, viewer, automation and webhook event workflows. It must use registered applications, authorised OAuth, least-privilege scopes, token security, consent, audit, revocation and current API terms. API pricing, rate limits, supported file formats and availability must be checked at deployment.

## 11. Local versus remote connector

- Remote Claude connector: Anthropic's cloud connects to a public HTTPS endpoint. It cannot directly access a user's localhost, office LAN or desktop Revit process.
- Local Revit add-in: runs inside Revit and has access to the active document through the Revit API. The included example only exports a limited inventory JSON.
- Local MCP: runs on the workstation and can accept a controlled inventory export or local data. This is appropriate for desktop-local workflows, not for Claude's cloud connector unless explicitly bridged through a secure, supported service.
- Cloud Autodesk integration: connect to ACC/APS through official APIs and explicit user authorisation. It does not automatically expose the current unsaved desktop model.

## 12. Release-specific caution

The included local add-in starter targets the Revit 2026 baseline and .NET 8 but has not been compiled against Autodesk API assemblies here. Autodesk documentation also flags a newer Revit 2026.5/.NET 10 add-in target; verify the exact product build before compiling, and maintain separate compatible builds where required. Rebuild and test for the exact release and avoid copying API code between Revit versions without checking the official developer guide.


## Revit inventory privacy

The v3.0.2 sample exporter is privacy-minimised and aggregate-only: it exports counts of levels, grids, sheets, non-template views and warnings, plus category counts and the Revit release/build. It omits the document title, local RVT path, element IDs/names, sheet numbers, view names, warning descriptions, geometry and parameters. Aggregate metadata can still reveal project context; users must inspect the JSON and have authority to disclose it before sharing.
