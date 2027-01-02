# 02 — Customer Journey and Order Lifecycle

## Lifecycle
1. **Acquire lead:** Google, WhatsApp, referral, content, paid campaign or B2B relationship.
2. **Create enquiry:** assign unique Lead ID; record source, contact consent and requested outcome.
3. **Discover requirement:** capture category, scope, location, budget, deadline, preferences, constraints and documents needed.
4. **Qualify:** check serviceability, feasibility, legal/regulatory restrictions, budget fit and urgency.
5. **Research solution:** compare appropriate product/service approaches and available partners.
6. **Prepare proposal:** scope, deliverables, price, tax, assumptions, exclusions, timeline, payment milestones, warranty and cancellation/refund terms.
7. **Customer approval:** obtain written acceptance and required consent.
8. **Collect payment:** use an approved payment method; issue receipt/invoice as applicable. Avoid paying vendors before customer funds and contract terms are clear.
9. **Create Order/Case ID:** freeze approved scope, price, selected partner, owner, milestones and acceptance criteria.
10. **Assign expert:** issue a work order/subcontract with deliverables, deadlines, confidentiality, safety, payment and escalation clauses.
11. **Execute:** partner posts milestone updates and evidence; VISMART tracks dependencies and customer decisions.
12. **Quality check:** inspect required evidence or arrange qualified inspection where needed.
13. **Customer acceptance:** record acceptance or specific defects; do not mark complete merely because the partner says so.
14. **Settle partner:** pay against agreed milestones and acceptance conditions.
15. **Close and learn:** final invoice/receipt, warranty record, feedback, complaint window, partner score and referral/retention follow-up.

## Order states
NEW → DISCOVERY → QUALIFIED → RESEARCH → QUOTED → AWAITING_CUSTOMER → PAYMENT_PENDING → READY_TO_ASSIGN → ASSIGNED → IN_PROGRESS → QC_PENDING → CUSTOMER_ACCEPTANCE → COMPLETED

Exception states: ON_HOLD, NEED_CUSTOMER_INPUT, PARTNER_DELAY, REWORK, DISPUTED, CANCELLED, REFUND_PENDING, REFUNDED.

Every state change must record actor, timestamp, reason and next action.

## Minimum order record
- Order ID; linked Lead ID and Customer ID
- Service/product category and versioned scope
- Customer outcome, location and deadline
- Quoted amount, tax, VISMART fee/margin and partner cost
- Payment status and transaction reference
- Partner ID and work-order reference
- Responsible VISMART case owner
- Milestones, due dates and evidence links
- Acceptance checklist and customer sign-off
- Warranty/support dates and complaint history
- Cancellation/refund terms and audit trail

## Customer communication standard
Acknowledge promptly during published business hours; give a realistic response time; send a quote only after scope is understood; proactively notify delays; never promise a completion date before partner capacity is confirmed.

## Data protection
Collect only information needed for the order. Explain purpose and retention. Restrict access to sensitive identity and financial documents. Use secure storage and approved sharing; never put customer documents in public repositories or public spreadsheets.
