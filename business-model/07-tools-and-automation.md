# 07 — Tools and Automation Architecture

## Principle
Start with the smallest reliable stack. Do not buy or build a large ERP before paid orders prove the workflow.

## Initial stack (verify current plan limits and pricing before purchase)
| Capability | Initial tool option | Role |
|---|---|---|
| Customer communication | WhatsApp Business; later official WhatsApp Business Platform | Enquiries, updates and support |
| Intake | Google Forms or controlled website form | Requirement capture |
| Master records | Google Sheets initially; migrate to database when needed | Service, partner, order and price records |
| Documents | Google Drive with restricted access | Quotes, contracts, evidence |
| CRM | Zoho Bigin or a suitable lightweight CRM | Lead and customer pipeline |
| Automation | n8n | Connect intake, CRM, notifications and reports |
| AI assistant | ChatGPT / API-based model | Draft research, summaries and proposals with human review |
| Payments | Approved payment gateway / bank transfer | Collection and reconciliation |
| Accounting | CA-approved accounting tool / Tally or equivalent | Books, tax and reconciliation |
| Reporting | Looker Studio or spreadsheet dashboard | Owner metrics |

Tool names are options, not a commitment to a paid plan. Check India availability, privacy terms, API restrictions and total cost before selecting.

## Systems to design
1. **Service/Product Master:** category, scenario, scope, documents, eligibility, pricing, TAT, exclusions and version.
2. **Customer & CRM:** lead source, consent, profile, interactions, follow-up and service history.
3. **Partner Master:** identity, category capability, documents, rate card, geography, capacity and score.
4. **Order/Case Management:** scope, quote, payment, assignment, milestones, QC, acceptance and closure.
5. **Finance Ledger:** customer receipts, vendor payable, taxes, direct costs, refunds and contribution.
6. **Knowledge Base:** research sources, policies, SOPs, templates and category rules.
7. **Owner Dashboard:** demand, conversion, cash, margin, ageing orders, quality and risk.

## AI agents — phased, supervised
- Intake assistant: classify enquiry and ask missing questions.
- Research assistant: gather options and cite source/date.
- Partner assistant: find matching approved partners; cannot approve new partners.
- Pricing assistant: calculate from verified cost inputs; cannot change approved prices.
- Proposal assistant: draft quote and scope.
- Operations assistant: remind owners of milestones and delays.
- Quality assistant: check required evidence against a checklist.
- Finance assistant: prepare reconciliation exceptions.
- CEO briefing assistant: summarise metrics and decisions required.

## Human approval gates
Human approval is mandatory for partner onboarding, final recommendation in high-risk categories, quote release, discounts, payment/refund, contracts, regulated work, customer-data export, order completion disputes and partner suspension.

## Security requirements
Use role-based access, MFA, least privilege, secure document links, backups, audit logs and retention rules. Never commit customer documents, API keys, passwords, tokens, private phone numbers or financial account details to GitHub.
