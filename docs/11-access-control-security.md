# 11 — Access Control and Security
## Principals and roles
Principals: human users; service accounts; future AI principals with named owner/policy; monitored break-glass administrator.
Suggested roles: Owner; System Administrator; Data Administrator; Data Manager; Data Entry Operator; Researcher; Verifier; Reviewer; Read-only User; Service Account. Roles are templates; permission and scope determine actual access.

## Actions and scopes
Actions: view, create, edit, submit_for_review, verify, approve, assign, export, archive, restore, delete, manage_schema, manage_users, manage_roles, manage_policies, manage_settings, manage_secret_reference, view_audit.
Scopes: workspace, module, category, record, field, document, action and future time-bound task scope.

## Policy and separation of duties
Default deny. Evaluate principal, action, resource, scope, classification and context. Log security-relevant denials.
No self-approval for sensitive submissions by default. Verifier cannot silently rewrite evidence. Service account cannot grant roles or alter policy. Future AI principal cannot elevate itself or approve its own high-impact actions. Ordinary admins cannot edit audit.

## Sensitive actions
Bulk export/delete/merge; role/permission changes; secret access/rotation; retention changes; disabling audit/backups/security; production changes; restricted data access require elevated access and configured human approval.

## Temporary access
Future feature: selected records/actions, expiry, reason and approver, auto-revocation, no self-extension, full audit.

## Controls and privacy
MFA for owner/admin where available; secure password hashing; session revocation; TLS; encryption at rest; secret manager; rate limiting; validation; safe upload; dependency scanning; data minimization; incident response.
Classification: Public, Internal, Confidential, Restricted. Collect only necessary data; mask sensitive values in logs/previews. Emergency controls revoke sessions, suspend compromised identities and restrict affected resources; review every action.
