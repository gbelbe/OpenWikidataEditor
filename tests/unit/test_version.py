"""Smoke test: package imports and version is set."""

from __future__ import annotations

import openwikidataeditor


def test_version_is_set() -> None:
    assert openwikidataeditor.__version__
    assert openwikidataeditor.__version__ != "0.0.0"
