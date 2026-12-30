# 03 — Information Architecture
## Primary navigation
Dashboard; Data Explorer; Categories & Schemas; Knowledge Center; AI Resources; Document Library; Quality & Verification; Import/Export; Relationships; Governance; Reports; Settings.

## Dashboard
Permission-filtered counts by category/status; review queue; quality issues; expiry/review dates; recent changes; import outcomes; backup/storage/index health; quick create/upload actions.

## Data Explorer
Category selector, search, advanced filters, configurable columns, sorting, pagination, saved views, permission-aware row actions and previewed bulk actions.

## Record profile
Overview; Fields; Relationships; Documents; Knowledge/SOP links; Sources & Evidence; Verification; Quality; Version History; restricted Activity/Audit.

## Categories & Schemas
Category list/details; field builder; validation; conditional visibility; preview; schema version; publish impact report; dependency checks before disabling.

## Knowledge Center and AI Resources
Knowledge articles, research, FAQs, policies and technical docs. AI Resources contains Skills, Prompts, SOPs/Playbooks, `ServicePlaybook`, `MessageTemplate`, `CommunicationPolicy`, Tool Registry, Templates, Training Examples, Evaluation Cases and Resource Maps. Marketing & Content Library contains `Campaign`, `Offer`, `ContentAsset` and `BrandGuideline`. These are **library/governance areas only** — not a message sender, publisher or agent runner.

## Document Library and Governance
Collections, canonical tags, metadata, preview, versions, linked records, classification, processing state, `LegalHold` and retention. Governance contains users, service accounts, roles, permissions, classification matrix, policies, audit, `RetentionPolicy`, `LegalHold`, `PrivacyRequest` (DSR), `QualityRule`/`QualityWaiver`, backup, scrubber reports and restore.

## Journeys
Create record: choose category → dynamic form → attach source → validate → draft → review → approve/activate.
Create skill: purpose → inputs/outputs → steps → link resources → tests → review → publish.
Upload source: authorize → upload/scan → classify → extract → link → review → index.
Resolve issue: inspect queue → correct/request evidence → revalidate → close with audit event.
