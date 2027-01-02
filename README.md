# VISMART Data Management System
Standalone product specification · Version 1.0 · 30 Dec 2026

This repository documents a standalone Data Management System (DMS). It manages structured records, categories/schemas, documents, knowledge, reusable AI skills, prompts, SOPs, tool references, verification, data quality, permissions, audit, import/export, search, backup and APIs.

**Boundary:** This is NOT the Business Management System, CRM, finance/accounting, marketing/social publishing, order/project execution, workflow automation builder or AI-agent orchestration runtime. Those are separate products and may integrate later through documented APIs. DMS stores and governs AI resources; it does not dispatch agents or execute delegated work.

## Documentation
- [01 Product vision](docs/01-product-vision.md)
- [02 Functional requirements](docs/02-functional-requirements.md)
- [03 Information architecture](docs/03-information-architecture.md)
- [04 UI/UX](docs/04-ui-ux-specification.md)
- [05 Architecture](docs/05-system-architecture.md)
- [06 Data model](docs/06-data-model.md)
- [07 Categories and records](docs/07-categories-and-records.md)
- [08 Knowledge, skills and prompts](docs/08-knowledge-skills-prompts.md)
- [09 Document management](docs/09-document-file-management.md)
- [10 Data quality and lifecycle](docs/10-data-quality-lifecycle.md)
- [11 Security and access](docs/11-access-control-security.md)
- [12 Search and relationships](docs/12-search-relationships.md)
- [13 Import/export](docs/13-import-export-migration.md)
- [14 Audit and backup](docs/14-audit-versioning-backup.md)
- [15 AI boundaries](docs/15-ai-assistance-boundaries.md)
- [16 API contract](docs/16-api-integration-contract.md)
- [17 Roadmap and testing](docs/17-roadmap-testing-decisions.md)
- [Glossary](GLOSSARY.md)
- [Contribution rules](CONTRIBUTING.md)

These are planning specifications, not a claim that the software is implemented. Mark requirements Proposed, Approved, In Development, Implemented, Deferred or Deprecated. Build one phase at a time and obtain owner approval before moving forward.

## Business operating model (separate from the DMS)
The DMS remains the governed data/knowledge product. VISMART's customer-facing managed-solutions business model is documented separately: [Business Model & Operating Blueprint](business-model/README.md). VISMART takes customer orders, selects qualified experts/vendors, manages delivery and quality, and coordinates after-sales support; it is not merely a directory or lead marketplace.
