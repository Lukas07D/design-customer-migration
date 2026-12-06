import re

PLZ_RULES = {
    "DE": r"^\d{5}$",
    "AT": r"^\d{4}$",
    "CH": r"^\d{4}$",
}

VAT_RULES = {
    "DE": r"^DE\d{9}$",
    "AT": r"^ATU\d{8}$",
    "CH": r"^CHE-\d{3}\.\d{3}\.\d{3}$",
}

EMAIL_RULE = r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$"


def validate_customer(row: dict) -> list[str]:
    errors = []
    country = (row.get("Land") or "").strip()

    if not (row.get("Kundennummer") or "").strip():
        errors.append("missing customer number")

    if not (row.get("Firma") or "").strip():
        errors.append("missing company name")

    if country not in PLZ_RULES:
        errors.append(f"unsupported country '{country}'")
        return errors

    plz = (row.get("PLZ") or "").strip()
    if not re.match(PLZ_RULES[country], plz):
        errors.append(f"invalid postal code '{plz}' for {country}")

    vat = (row.get("UStIdNr") or "").strip()
    if not vat:
        errors.append("missing VAT id")
    elif not re.match(VAT_RULES[country], vat):
        errors.append(f"invalid VAT id '{vat}' for {country}")

    email = (row.get("EMail") or "").strip()
    if not re.match(EMAIL_RULE, email, re.IGNORECASE):
        errors.append(f"invalid e-mail '{email}'")

    return errors
