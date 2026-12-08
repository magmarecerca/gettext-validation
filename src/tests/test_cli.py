from pathlib import Path

from gettext_validation.cli import main


FIXTURES = Path(__file__).parent / "fixtures"


def test_cli_success(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["po-checker", str(FIXTURES / "valid")],
    )

    exit_code = main()

    captured = capsys.readouterr()

    assert exit_code == 0
    assert "Checking .po files" in captured.out
    assert "No errors found." in captured.out


def test_cli_with_errors(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["po-checker", str(FIXTURES / "invalid")],
    )

    exit_code = main()

    captured = capsys.readouterr()

    assert exit_code == 1
    assert "ERROR(S) IN THE TRANSLATION FILES" in captured.out


def test_cli_missing_directory(monkeypatch, capsys, tmp_path):
    missing_directory = tmp_path / "does-not-exist"

    monkeypatch.setattr(
        "sys.argv",
        ["po-checker", str(missing_directory)],
    )

    exit_code = main()

    captured = capsys.readouterr()

    assert exit_code == 0
    assert "No errors found." in captured.out


def test_cli_help(monkeypatch):
    monkeypatch.setattr("sys.argv", ["po-checker", "--help"])

    try:
        main()
    except SystemExit as exc:
        assert exc.code == 0
