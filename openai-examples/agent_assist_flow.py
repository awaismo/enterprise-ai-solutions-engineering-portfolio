from dataclasses import dataclass

@dataclass
class CustomerContext:
    customer_id: str
    segment: str
    crm_status: str
    recent_cases: list[str]

def build_agent_assist_prompt(transcript: str, context: CustomerContext) -> str:
    return f'''
You are assisting a contact centre agent in real time.

Customer ID: {context.customer_id}
Segment: {context.segment}
CRM status: {context.crm_status}
Recent cases: {", ".join(context.recent_cases)}

Transcript:
{transcript}

Provide:
- likely customer intent
- recommended next best action
- risk or compliance warnings
- suggested agent response
'''

if __name__ == "__main__":
    context = CustomerContext(
        customer_id="CUST-12345",
        segment="Enterprise",
        crm_status="Active",
        recent_cases=["Payment query", "Address update"]
    )

    transcript = "I am travelling and I think my card has been stolen."
    print(build_agent_assist_prompt(transcript, context))
