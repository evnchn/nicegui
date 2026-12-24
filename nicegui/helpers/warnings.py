import re
from collections.abc import Container

from ..logging import log

_OLD_HTML_ID_LOOKUP = re.compile(r'''(?:getElementById\(\s*["'`]|querySelector(?:All)?\(\s*["'`][^"'`]*#)c(\d+)\b''')
_shown_warnings: set[str] = set()


def warn_once(message: str, *, stack_info: bool = False) -> None:
    """Print a warning message only once."""
    if message not in _shown_warnings:
        log.warning(message, stack_info=stack_info)
        _shown_warnings.add(message)


def warn_about_old_html_ids(code: str, element_ids: Container[int]) -> None:
    """Warn if JavaScript code looks up an existing element by its ID from before 4.0 (``c12`` instead of ``ng-12``)."""
    if any(int(match[1]) in element_ids for match in _OLD_HTML_ID_LOOKUP.finditer(code)):
        warn_once('JavaScript code looks up an element by "c<id>", but since NiceGUI 4.0 its HTML ID is "ng-<id>". '
                  'Use getHtmlElement(element.id) in JavaScript or element.html_id in Python instead.', stack_info=True)


def reset() -> None:
    """Forget which warnings have already been shown (e.g. between tests)."""
    _shown_warnings.clear()
