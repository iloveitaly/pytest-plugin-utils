"""Static checks that public signatures stay explicit.

Pytest does not collect this module: nothing here is named test_*.
ty still checks it.
"""

from typing import assert_type

import pytest_plugin_utils
from pytest_plugin_utils.version import get_version, is_local_source_checkout


def check_public_api() -> None:
    assert_type(pytest_plugin_utils.__version__, str)
    assert_type(get_version(), str)
    assert_type(is_local_source_checkout(), bool)
