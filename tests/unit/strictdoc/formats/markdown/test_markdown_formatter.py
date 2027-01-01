"""
Tests for the line wrapping of Markdown text (document_line_width option).
"""

import pytest

from strictdoc.formats.markdown.formatter import wrap_md_text

LONG_CODE = "a = 1\nmessage = " + '"' + "long string " * 8 + '"'
LONG_PROSE = ("word " * 20).strip()


@pytest.mark.parametrize(
    ("opening", "closing"),
    [
        ("```python", "```"),
        ("~~~", "~~~"),
        ("````", "````"),
        ("```", "`````"),
    ],
)
def test_01_keeps_fenced_code_with_empty_lines(
    opening: str, closing: str
) -> None:
    text = f"{opening}\nimport os\n\n{LONG_CODE}\n\nprint(a)\n{closing}"

    assert wrap_md_text(text, 80) == text


def test_02_shorter_or_other_fence_does_not_close_the_block() -> None:
    text = f"````\n```\n\n~~~~\n\n{LONG_CODE}\n\nprint(a)\n````"

    assert wrap_md_text(text, 80) == text


def test_03_wraps_prose_after_fenced_code() -> None:
    code = f"```\nimport os\n\n{LONG_CODE}\n\nprint(a)\n```"

    output = wrap_md_text(f"{code}\n\n{LONG_PROSE}", 80)

    assert output.startswith(f"{code}\n\n")
    prose = output[len(code) + 2 :]
    assert prose.split() == LONG_PROSE.split()
    assert all(len(line) <= 80 for line in prose.split("\n"))


def test_04_inline_code_with_three_backticks_does_not_open_a_block() -> None:
    output = wrap_md_text(f"```code``` is inline.\n\n{LONG_PROSE}", 80)

    assert all(len(line) <= 80 for line in output.split("\n"))
