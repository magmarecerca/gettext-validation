import pytest

from gettext_validation.html_validator import validate_html


def test_equivalent_html():
    assert validate_html(
        "<strong>Hello</strong>",
        "<strong>Hola</strong>",
    ) == []


def test_different_tags():
    errors = validate_html(
        "<strong>Hello</strong>",
        "<em>Hola</em>",
    )

    assert errors


def test_missing_closing_tag():
    errors = validate_html(
        "<strong>Hello</strong>",
        "<strong>Hola",
    )

    assert errors


def test_missing_break():
    errors = validate_html(
        "Hello<br>Hello",
        "Hola Hola",
    )

    assert errors


def test_invalid_nesting():
    errors = validate_html(
        "<strong><em>Hello</em></strong>",
        "<strong><em>Hola</strong></em>",
    )

    assert errors


def test_html_with_void_tags():
    assert validate_html(
        '<p>Hello<br><img src="hello.png"></p>',
        '<p>Hola<br><img src="hola.png"></p>',
    ) == []


def test_plain_text():
    assert validate_html("Hello world", "Hola mundo") == []


def test_different_nesting():
    errors = validate_html(
        "<strong><em>Hello</em></strong>",
        "<em><strong>Hola</strong></em>",
    )

    assert errors
