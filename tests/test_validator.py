from migration.validator import validate_customer


def make_row(**changes):
    row = {
        "Kundennummer": "1",
        "Firma": "Test GmbH",
        "Strasse": "Weg 1",
        "PLZ": "80331",
        "Ort": "München",
        "Land": "DE",
        "UStIdNr": "DE123456789",
        "EMail": "a@test.de",
    }
    row.update(changes)
    return row


def test_valid_row_has_no_errors():
    assert validate_customer(make_row()) == []


def test_missing_company_name():
    assert "missing company name" in validate_customer(make_row(Firma=""))


def test_missing_column_does_not_crash():
    row = make_row()
    del row["EMail"]
    assert any("e-mail" in e for e in validate_customer(row))


def test_german_postal_code_needs_5_digits():
    errors = validate_customer(make_row(PLZ="1234"))
    assert any("postal code" in e for e in errors)


def test_austrian_row_is_valid():
    row = make_row(Land="AT", PLZ="1070", UStIdNr="ATU12345678")
    assert validate_customer(row) == []


def test_swiss_vat_format():
    row = make_row(Land="CH", PLZ="8001", UStIdNr="CHE-123.456.789")
    assert validate_customer(row) == []


def test_unsupported_country():
    assert validate_customer(make_row(Land="PL")) == ["unsupported country 'PL'"]


def test_invalid_email():
    errors = validate_customer(make_row(EMail="no-at-sign.de"))
    assert any("e-mail" in e for e in errors)
