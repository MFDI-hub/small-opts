"""Placeholder tests.

Delete these once you have real tests; they exist so that a freshly generated
project passes `make test` including its coverage gate.
"""

from __future__ import annotations

import small_opts
from small_opts import small_opts as cli


def test_version_is_a_string() -> None:
    assert isinstance(small_opts.__version__, str)


def test_main_runs() -> None:
    assert cli.main() is None


def test_python_m_entrypoint() -> None:
    import importlib

    entry = importlib.import_module("small_opts.__main__")
    assert entry.main is cli.main
