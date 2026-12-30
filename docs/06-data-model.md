# 06 — Core Data Model
Logical and constraint-level model; final PostgreSQL DDL migrations and benchmarked indexes are created during implementation.

## Global Rules (apply to every tenant-scoped entity)
- **Primary key:** immutable `UUID` (v4 or UUIDv7 for locality).
- **Tenant isolation:** mandatory `workspace_id UUID NOT NULL` referencing `Workspace(id)` — indexed and Row-Level-Security (RLS) ready from Day 1, even in single-workspace mode.
- **Public identifier:** separate immutable `public_ref` (format: `<CAT_PREFIX>-<YYYY>-<SEQ>`, generated via atomic sequence, never reused). Merged/retired refs map via `AliasRedirect`.
- **Concurrency:** mandatory `version_number INTEGER NOT NULL DEFAULT 1` for optimistic locking (`ETag` / `If-Match`).
- **Timestamps:** UTC `TIMESTAMPTZ` (`created_at`, `updated_at`); calendar dates use `DATE` (no timezone shift).
- **Foreign keys & deletes:** explicit `ON DELETE RESTRICT` for governed entities (no accidental cascade destruction); `SET NULL` only for optional non-evidence pointers.
- **Configurable fields (`JSONB`):** used **only** for schema-validated scalar/structured custom values. **Relations and file links MUST live in normalized join tables (`RecordRelation`, `EntityFileLink`)** so PostgreSQL enforces referential integrity.
- **Numeric precision:** money uses `NUMERIC(18,4)` + explicit ISO-4217 currency code; never binary float.
- **Soft delete & uniqueness:** partial unique indexes (`WHERE deleted_at IS NULL`) vs reserved-key rules defined per category; soft-deleted IDs remain reserved for audit/reference integrity.
- **PII & classification:** every entity/field carries `classification` (`Public`, `Internal`, `Confidential`, `Restricted`) and `contains_pii` / `pii_type` metadata.

## Entities

### Identity, Workspaces & Access
- **Workspace:** `id`, `slug` (unique), `name`, `default_locale`, `status`, `settings_json`, timestamps.
- **User:** `id`, `workspace_id`, `display_name`, normalized unique `email`, `status`, `mfa_enabled`, `locale`, timestamps.
- **ServiceAccount / AIPrincipal:** `id`, `workspace_id`, `name`, `kind` (`service`/`ai`), `owner_user_id`, `status`, `key_ref`, `expires_at`, `max_scopes`.
- **Role / Permission / RolePermission / UserRole:** configurable roles, stable permission keys, scoped assignments (`workspace`, `module`, `category`, `record`, `field`, `document`, `action`, `time_bound`), expiry and approver metadata.

### Categories, Schemas & Controlled Vocabularies
- **Category:** `id`, `workspace_id`, `key` (immutable), `prefix` (for `public_ref`), `display_name`, `i18n_labels`, `description`, `status`, `owner_id`, `current_schema_version_id`, `retention_policy_id`, `default_classification`, `duplicate_strategy`, `unique_key_policy`, `review_interval_days`, `version_number`.
- **SchemaVersion:** `id`, `workspace_id`, `category_id`, `version`, `status` (`draft`/`published`/`deprecated`), `definition_json`, `migration_mode` (`lazy`/`eager`), `impact_report_json`, `created_by`, `approved_by`, `published_at`.
- **FieldDefinition:** `id`, `schema_version_id`, `key` (immutable), `alias_keys[]`, `label`, `i18n_labels`, `help_text`, `field_type` (one of 24 canonical types), `required`, `required_rollout` (`immediate`/`on_next_edit`), `default_value`, `validation_rules`, `cross_field_rules`, `options_json`, `visibility_expr`, `searchable`, `classification`, `pii_flag`, `display_order`.
- **Tag / Taxonomy / EntityTag:** controlled canonical `slug`, `display_name`, `taxonomy_group`, `synonyms[]`, `parent_tag_id`, `status` (`active`/`merged`/`deprecated`); prevents tag sprawl.
- **Collection / EntityCollection:** curated document/resource groupings with explicit access policy.

### Records, Versioning & Relationships
- **Record:** `id`, `workspace_id`, `public_ref` (unique per workspace), `category_id`, `schema_version_id`, `title`, `i18n_titles`, `locale`, `lifecycle_status`, `verification_state`, `quality_status`, `classification`, `contains_pii`, `data_jsonb` (validated scalars/groups only), `version_number`, `created_by`, `updated_by`, `archived_at`, `deleted_at`, timestamps.
- **RecordVersion:** `id`, `workspace_id`, `record_id`, `version_number`, `schema_version_id`, `snapshot_jsonb`, `changed_fields[]`, `change_reason`, `is_meaningful`, `batch_id`, `created_by`, `created_at` (append-only).
- **RecordRelation:** `id`, `workspace_id`, `source_type`, `source_id`, `target_type`, `target_id`, `relation_type`, `inverse_label`, `valid_from`, `valid_to`, `status`, `confidence`, `metadata_json`, `created_by`, `created_at` (unique active tuple; DAG cycle check for `supersedes` and `derived_from`).
- **AliasRedirect:** `id`, `workspace_id`, `entity_type`, `old_id_or_ref`, `canonical_entity_id`, `reason` (`merge`/`rename`), `merge_batch_id`, `created_at`.

### Documents, Provenance & Lineage
- **Document:** `id`, `workspace_id`, `public_ref`, `title`, `current_version_id`, `classification`, `contains_pii`, `owner_id`, `retention_policy_id`, `legal_hold_active`, `deleted_at`, `version_number`, timestamps.
- **DocumentVersion:** `id`, `workspace_id`, `document_id`, `version_number`, `safe_filename`, `original_filename`, `storage_key` (never exposed), `mime_detected`, `size_bytes`, `sha256`, `scan_status`, `processing_state`, `extractor_name`, `extractor_version`, `derived_text_ref`, `change_note`, `uploaded_by`, `created_at`.
- **EntityFileLink:** `id`, `workspace_id`, `entity_type`, `entity_id`, `field_key` (optional), `document_id`, `pinned_version_id` (optional), `purpose`, `created_by`, `created_at`.
- **SourceReference:** `id`, `workspace_id`, `entity_type`, `entity_id`, `field_key` (nullable = record-level; populated = **field-level provenance**), `source_type` (`document`/`url`/`manual`/`import`/`ai_draft`), `document_version_id`, `external_uri`, `url_snapshot_document_id`, `title`, `publisher`, `published_at`, `accessed_at`, `evidence_note`, `citation_anchor_id`, `status` (`active`/`broken`/`superseded`/`retracted`).
- **CitationAnchor:** `id`, `workspace_id`, `document_version_id`, `page_number`, `section_heading`, `char_start`, `char_end`, `row_col_ref`, `excerpt_hash`.
- **LineageEdge:** `id`, `workspace_id`, `upstream_type`, `upstream_id`, `downstream_type`, `downstream_id`, `transformation` (`ocr`/`ai_extract`/`import`/`derive`/`embed`), `model_or_tool_version`, `created_at`.

### Knowledge & AI Resource Library
- **KnowledgeItem / KnowledgeVersion:** `id`, `workspace_id`, `public_ref`, `title`, `i18n_content`, `body`, `category_id`, `status`, `owner_id`, `current_version_id`, `classification`, `review_due_at`, `version_number`; immutable version snapshots.
- **Skill / SkillVersion:** `id`, `workspace_id`, `slug`, `name`, `purpose`, `triggers`, `input_schema`, `output_schema`, `procedure`, `constraints`, `permission_scopes`, `examples`, `tests`, `status`, `owner_id`, `current_version_id`, `changelog`, `version_number`.
- **PromptTemplate / PromptVersion:** `id`, `workspace_id`, `name`, `purpose`, `body`, `variable_schema`, `examples`, `constraints`, `model_notes`, `tests`, `status`, `current_version_id`, `version_number`.
- **SOP / SOPVersion:** `id`, `workspace_id`, `title`, `objective`, `scope`, `preconditions`, `steps`, `checklist`, `exceptions`, `escalation`, `completion_criteria`, `status`, `owner_id`, `review_due_at`, `current_version_id`, `version_number`.
- **ResourcePin:** `id`, `workspace_id`, `parent_type`, `parent_version_id`, `child_type`, `child_id`, `pinned_child_version_id` (enforces zero silent drift on approved Skills/SOPs).
- **ToolReference:** `id`, `workspace_id`, `name`, `vendor`, `capabilities`, `scopes`, `connection_type`, `secret_ref_id` (never plaintext secret), `limits`, `cost_notes`, `docs_url`, `status`, `version_number`.
- **EvaluationCase:** `id`, `workspace_id`, `resource_type`, `resource_version_id`, `dataset_kind` (`synthetic`/`real_sanitized`), `license_or_rights`, `pii_scrubbed_by`, `input_fixture`, `expected_output`, `rubric`, `pass_criteria`, `last_result`, `evaluated_at`.

### Marketing, Content and Channel Playbooks (Library Only)
- **Campaign:** `id`, `workspace_id`, `public_ref`, `name`, `objective`, `target_regions[]`, `locale`, `start_at`, `end_at`, `status`, `owner_id`, `version_number`.
- **Offer:** `id`, `workspace_id`, `service_record_id`, `title`, `pricing_numeric` (`NUMERIC(18,4)`), `currency_code`, `eligibility`, `exclusions`, `disclaimer`, `valid_from`, `valid_to`, `source_reference_id`, `status` (auto-flips to `Expired` after `valid_to`), `version_number`.
- **ContentAsset / ContentAssetVersion:** `id`, `workspace_id`, `campaign_id`, `asset_type` (`post`/`caption`/`reel_script`/`banner`/`video`), `platform_specs`, `body`, `i18n_content`, `hashtags[]`, `cta`, `license_or_rights`, `classification`, `status`, `current_version_id`, `owner_id`, `version_number` (media linked via `EntityFileLink`).
- **BrandGuideline:** `id`, `workspace_id`, `locale`, `tone_rules`, `greeting_closing`, `forbidden_claims[]`, `approved_terms[]`, `status`, `version_number`.
- **ServicePlaybook / ServicePlaybookVersion:** `id`, `workspace_id`, `service_record_id`, `automation_tier` (`manual_only`/`copilot_draft`/`safe_auto`/`connected_ecosystem`), `intake_questions_json`, `doc_checklist_json`, `payment_milestones_json` (metadata only), `otp_rules_json` (**zero live OTP storage**), `followup_schedule_json`, `handoff_triggers_json`, `status`, `current_version_id`, `owner_id`, `version_number`.
- **MessageTemplate / MessageTemplateVersion:** `id`, `workspace_id`, `channel` (`whatsapp`/`sms`/`email`/`ai_call`), `locale`, `external_template_id`, `body`, `variable_schema`, `category` (`transactional`/`promotional`/`otp_notice`), `review_due_at`, `status`, `current_version_id`, `version_number`.
- **CommunicationPolicy:** `id`, `workspace_id`, `timezone` (e.g., `Asia/Kolkata`), `quiet_hours_promo`, `quiet_hours_transactional`, `max_followups_per_day`, `opt_out_keywords[]`, `ai_disclosure_text`, `no_guess_handoff_enabled`, `no_unilateral_refusal`, `status`, `approved_by`, `version_number`.

### Quality, Verification, Privacy & Operations
- **QualityRule:** `id`, `workspace_id`, `category_id`, `rule_key`, `rule_type` (`field`/`cross_field`/`cross_record`/`duplicate`/`freshness`), `severity` (`blocker`/`warning`/`info`), `expression_json`, `active`.
- **QualityIssue:** `id`, `workspace_id`, `entity_type`, `entity_id`, `field_key`, `rule_id`, `issue_type`, `severity`, `status` (`open`/`in_progress`/`waived`/`resolved`), `detected_at`, `assigned_to`, `resolved_by`, `resolved_at`, `details_json`.
- **QualityWaiver:** `id`, `workspace_id`, `issue_id`, `reason`, `approved_by`, `approved_at`, `expires_at`, `status`.
- **Verification:** `id`, `workspace_id`, `entity_type`, `entity_id`, `entity_version_number`, `fields_checked[]`, `source_reference_ids[]`, `reviewer_id`, `decision` (`verified`/`partial`/`rejected`/`needs_evidence`), `reason`, `policy_version`, `verified_at`, `next_review_at`, `invalidated_by_version` (auto-set on material edit).
- **RetentionPolicy:** `id`, `workspace_id`, `name`, `duration_days`, `clock_trigger` (`created_at`/`archived_at`/`last_verified_at`/`expiry_date`), `disposal_action` (`archive`/`anonymize`/`purge`), `conflict_rule` (`longest_wins`), `approved_by`, `status`.
- **LegalHold:** `id`, `workspace_id`, `matter_name`, `reason`, `scope_type`, `scope_ids[]`, `placed_by`, `placed_at`, `released_by`, `released_at`, `status`.
- **PrivacyRequest (DSR):** `id`, `workspace_id`, `subject_ref`, `request_type` (`access`/`correction`/`erasure`/`consent_withdrawal`), `status`, `due_at`, `systems_cleared_json` (`db`, `storage`, `ocr`, `search`, `vectors`, `exports`, `backup_key_shred`), `verified_by`, `completed_at`.
- **EmbeddingRecord:** `id`, `workspace_id`, `entity_type`, `entity_id`, `entity_version_number`, `citation_anchor_id`, `classification`, `model_name`, `model_version`, `vector_ref`, `acl_epoch`, `indexed_at` (deleted/suppressed synchronously on ACL change or delete).
- **SavedView:** `id`, `workspace_id`, `owner_id`, `visibility` (`personal`/`shared`), `category_id`, `filters_json`, `columns_json`, `sort_json`.
- **Notification:** `id`, `workspace_id`, `recipient_id`, `kind`, `entity_type`, `entity_id`, `message`, `due_at`, `read_at`, `created_at`.
- **IdempotencyKey:** `workspace_id`, `key`, `endpoint_or_job`, `request_hash`, `response_ref`, `expires_at` (unique composite).
- **BatchOperation:** `id`, `workspace_id`, `kind` (`import`/`bulk_edit`/`merge`/`delete`), `actor_id`, `affected_count`, `status`, `undo_available_until`, `rollback_payload_ref`, `created_at`.
- **ImportJob / ImportRow:** `id`, `workspace_id`, `batch_id`, `category_id`, `file_sha256`, `encoding`, `date_locale`, `mapping_json`, `upsert_key`, `options_json`, `status`, `totals_json`, row outcomes (`accepted`/`rejected`/`duplicate`/`updated`), line numbers and error codes.
- **BackupRun:** `id`, `backup_type`, `db_lsn_or_snapshot_id`, `storage_manifest_ref`, `worm_locked`, `encrypted`, `size_bytes`, `checksum`, `status`, `started_at`, `completed_at`, `restore_drill_status`, `restore_drill_at`, `measured_rpo_seconds`, `measured_rto_seconds`.
- **AuditEvent:** `id`, `workspace_id`, `actor_type`, `actor_id`, `action`, `entity_type`, `entity_id`, `request_id`, `reason`, `outcome`, `safe_diff_json` (**allowlisted non-PII summary only**), `created_at` (append-only, WORM-protected).

## Modeling & Index Strategy Notes
- Composite indexes always start with `workspace_id` for multi-tenant performance.
- Hot category fields used for frequent sorting/filtering/uniqueness promote to PostgreSQL **generated stored columns** or indexed shadow tables instead of slow unindexed JSONB scans.
- `RecordRelation` and `EntityFileLink` guarantee zero broken references via foreign keys + unique active constraints.
- Every `Record`, `KnowledgeItem`, `Skill`, `PromptTemplate`, `SOP`, and `Document` shares the same **versioned snapshot + restore-as-new-version** pattern.
- Reference/seed data (default permissions, relation types, base locales) is version-controlled separately from DDL migrations and user data.
