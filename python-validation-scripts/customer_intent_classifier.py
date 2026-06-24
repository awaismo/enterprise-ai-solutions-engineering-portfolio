def classify_intent(transcript: str) -> str:
    text = transcript.lower()

    if any(word in text for word in ["lost card", "stolen card", "block card"]):
        return "card_lost_or_stolen"

    if any(word in text for word in ["payment", "premium", "renewal"]):
        return "payment_or_renewal"

    if any(word in text for word in ["claim", "accident", "damage"]):
        return "insurance_claim"

    return "general_enquiry"

if __name__ == "__main__":
    examples = [
        "I lost my card while travelling and need it blocked.",
        "I want to pay my renewal premium.",
        "I need to report a car accident claim."
    ]

    for example in examples:
        print(example, "=>", classify_intent(example))
