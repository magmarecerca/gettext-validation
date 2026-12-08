
from pathlib import Path

from babel.messages.pofile import read_po, PoFileError

from gettext_validation.html_validator import validate_html


def check_file(filename: Path) -> dict:
    """Check a PO file for syntax errors, missing and fuzzy translations."""

    try:
        with filename.open("r", encoding="utf-8") as file:
            catalog = read_po(file, abort_invalid=True)

    except (OSError, UnicodeError, PoFileError, ValueError) as exc:
        return {
            "filename": filename,
            "valid": False,
            "missing": 0,
            "fuzzy": 0,
            "error": str(exc),
        }

    # Validate translation formats (Python placeholders, etc.)
    validation_errors = [
        f"Line {message.lineno}: {error} | { ' '.join(message.string.split()) }"
        for message, errors in catalog.check()
        for error in errors
    ]

    # Validate HTML tags in messages and translations
    for message in catalog:
        if not message.id or not message.string:
            continue

        source = message.id

        if isinstance(source, tuple):
            continue

        translations = (
            message.string
            if isinstance(message.string, tuple)
            else (message.string,)
        )

        for translation in translations:
            if not translation:
                continue

            html_errors = validate_html(source, translation)

            validation_errors.extend(
                f"Line {message.lineno}: {error} | { ' '.join(message.string.split()) }"
                for error in html_errors
            )

    # Count missing translations
    missing = sum(
        1
        for message in catalog
        if message.id and (
            any(not value for value in message.string)
            if isinstance(message.string, tuple)
            else not message.string
        )
    )

    # Count fuzzy translations
    fuzzy = sum(
        1
        for message in catalog
        if message.id and message.fuzzy
    )

    return {
        "filename": filename,
        "valid": not validation_errors,
        "missing": missing,
        "fuzzy": fuzzy,
        "error": "\n\t".join(validation_errors) or None,
    }


def check_directory(directory: Path) -> list[dict]:
    """Recursively check all PO files in a directory."""

    return [
        check_file(filename)
        for filename in sorted(directory.rglob("*.po"))
        if filename.is_file()
    ]
