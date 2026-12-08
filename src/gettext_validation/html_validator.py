
from html.parser import HTMLParser


VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img",
    "input", "link", "meta", "param", "source", "track", "wbr",
}


class HTMLTagParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.tags = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(("start", tag))

        if tag not in VOID_TAGS:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        self.tags.append(("end", tag))

        if not self.stack:
            self.errors.append(f"Unexpected closing tag: </{tag}>")
        elif self.stack[-1] != tag:
            self.errors.append(f"Mismatched closing tag: </{tag}>")
        else:
            self.stack.pop()

    def close(self):
        super().close()

        for tag in self.stack:
            self.errors.append(f"Unclosed tag: <{tag}>")

        self.stack.clear()


def validate_html(source: str, translation: str) -> list[str]:
    """Validate HTML syntax and equivalent tag structure."""

    source_parser = HTMLTagParser()
    translation_parser = HTMLTagParser()

    source_parser.feed(source)
    source_parser.close()

    translation_parser.feed(translation)
    translation_parser.close()

    errors = [
        f"Invalid HTML in source: {error}"
        for error in source_parser.errors
    ]

    errors.extend(
        f"Invalid HTML in translation: {error}"
        for error in translation_parser.errors
    )

    if source_parser.tags != translation_parser.tags:
        errors.append("HTML tags differ between source and translation")

    return errors
