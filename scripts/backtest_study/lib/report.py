"""Section-header printers shared by the study reports.

Many studies each carried a private copy of `hdr`. The output is quoted in
`research/`, so the text is byte-identical to what those copies printed: a blank
line, a rule, the title, a rule. Two rule widths were in use (78 and 100), so
there are two functions. This module argues nothing.
"""
from __future__ import annotations


def hdr(title: str) -> None:
    """Blank line, 78-column rule, title, rule."""
    print(f"\n{'=' * 78}\n{title}\n{'=' * 78}")


def hdr100(title: str) -> None:
    """The same header with a 100-column rule."""
    print(f"\n{'=' * 100}\n{title}\n{'=' * 100}")
