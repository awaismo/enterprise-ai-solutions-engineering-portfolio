import json
from pathlib import Path

REQUIRED_FIELDS = ["id", "externalId", "category", "serviceOrderItem"]

def validate_service_order(payload: dict) -> list[str]:
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in payload:
            errors.append(f"Missing required field: {field}")

    items = payload.get("serviceOrderItem", [])
    if not isinstance(items, list) or not items:
        errors.append("serviceOrderItem must be a non-empty list")
        return errors

    for item in items:
        service = item.get("service", {})
        characteristics = service.get("serviceCharacteristic", [])
        characteristic_names = {c.get("name") for c in characteristics}

        if "contactCentrePlatform" not in characteristic_names:
            errors.append("Missing contactCentrePlatform characteristic")

        if "crmPlatform" not in characteristic_names:
            errors.append("Missing crmPlatform characteristic")

        if "securityModel" not in characteristic_names:
            errors.append("Missing securityModel characteristic")

    return errors

if __name__ == "__main__":
    path = Path("../tmf-api-examples/service-order-example.json")
    payload = json.loads(path.read_text())

    validation_errors = validate_service_order(payload)

    if validation_errors:
        print("Validation failed:")
        for error in validation_errors:
            print(f"- {error}")
    else:
        print("Validation passed.")
