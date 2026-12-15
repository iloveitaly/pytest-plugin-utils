"""Test pytest-plugin-utils."""

import pytest_plugin_utils


def test_import() -> None:
    """Test that the package can be imported."""
    assert isinstance(pytest_plugin_utils.__name__, str)


def test_version() -> None:
    """Test that the version is available."""
    assert isinstance(pytest_plugin_utils.__version__, str)
