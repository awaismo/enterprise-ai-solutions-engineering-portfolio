# Voice AI Enterprise Call Flow

## Scenario

A customer calls a bank or insurance provider. The organisation wants to use Voice AI to authenticate the customer, understand intent, complete simple actions, and escalate to a human agent when needed.

## Flow

1. Customer calls enterprise number.
2. Call enters PSTN/SIP trunk and reaches SBC.
3. SBC routes to contact centre platform.
4. Contact centre invokes Voice AI agent.
5. Voice AI performs greeting and intent capture.
6. AI retrieves customer context from CRM.
7. AI checks policy and compliance rules.
8. If low-risk, AI completes the task via enterprise APIs.
9. If high-risk, emotional, regulated, or complex, AI escalates to a human agent.
10. Full transcript, summary, action log, and audit trail are written back to CRM.

## Example Use Cases

- Lost card
- Appointment booking
- Policy renewal
- Payment reminder
- Claim status update
- Order status query
- Contact centre deflection
- Agent assist
- After-call summarisation

## Key Controls

- Identity and access management
- PII redaction
- Consent capture
- Audit logging
- Human-in-the-loop escalation
- Latency monitoring
- Quality assurance
- Compliance review
