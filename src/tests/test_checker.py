from pathlib import Path

from gettext_validation.checker import check_file, check_directory

FIXTURES = Path(__file__).parent / "fixtures"


def test_valid_file():
    result = check_file(FIXTURES / "valid" / "valid.po")

    assert result["valid"] is True
    assert result["missing"] == 0
    assert result["fuzzy"] == 0


def test_missing_translations():
    result = check_file(FIXTURES / "invalid" / "missing.po")

    assert result["valid"] is True
    assert result["missing"] == 1
    assert result["fuzzy"] == 0


def test_fuzzy_translations():
    result = check_file(FIXTURES / "invalid" / "fuzzy.po")

    assert result["valid"] is True
    assert result["fuzzy"] == 1


def test_invalid_file():
    result = check_file(FIXTURES / "invalid" / "invalid.po")

    assert result["valid"] is False
    assert result["error"] is not None


def test_invalid_format():
    result = check_file(FIXTURES / "invalid" / "invalid_format.po")

    assert result["valid"] is False
    assert result["error"] is not None



def test_check_directory(tmp_path):
    (tmp_path / "valid.po").write_text(
        'msgid ""\nmsgstr ""\n'
        '"Content-Type: text/plain; charset=UTF-8\\n"\n\n'
        'msgid "Hello"\nmsgstr "Hola"\n',
        encoding="utf-8",
    )

    results = check_directory(tmp_path)

    assert len(results) == 1
    assert results[0]["valid"] is True
