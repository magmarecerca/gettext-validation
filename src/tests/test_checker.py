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


def test_check_valid_directory(tmp_path):
    results = check_directory(FIXTURES / "valid")

    assert len(results) > 0
    assert results[0]["valid"] is True


def test_check_invalid_directory(tmp_path):
    results = check_directory(FIXTURES / "invalid")

    assert len(results) > 0
    assert not results[0]["valid"] or results[0]["fuzzy"] > 0


def test_valid_html():
    result = check_file(FIXTURES / "valid" / "valid_html.po")

    assert result["valid"] is True
    assert result["error"] is None


def test_invalid_html_tags():
    result = check_file(FIXTURES / "invalid" / "invalid_html.po")

    assert result["valid"] is False
    assert "HTML tags differ" in result["error"]
