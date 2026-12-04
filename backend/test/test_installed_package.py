"""Verify the tests exercise the installed application, not the checkout.

These tests are marked installed. They run only in the installed run, from
outside the checkout, as pyproject.toml describes; from the checkout the first
would fail by design.
"""

import pkgutil
import sysconfig
from pathlib import Path

import pytest
import src

pytestmark = pytest.mark.installed


@pytest.mark.requirement(None)
@pytest.mark.id("TC-PACKAGE-001")
def test_the_application_comes_from_its_installed_package() -> None:
    """Infrastructure smoke test: the tests import the installed application."""
    # Given the tests run from outside the checkout
    site_packages = Path(sysconfig.get_path("purelib")).resolve()

    # When the application's package is located
    location = Path(src.__path__[0]).resolve()

    # Then it is the installed package, not the checkout's source
    assert location.is_relative_to(site_packages), location


@pytest.mark.requirement(None)
@pytest.mark.id("TC-PACKAGE-002")
def test_the_installed_application_leaves_its_tests_out() -> None:
    """Infrastructure smoke test: no test package is installed with the app."""
    # Given the installed application
    # When its packages are listed
    packages = [module.name for module in pkgutil.walk_packages(src.__path__, "src.")]

    # Then none of them is a test package
    assert [name for name in packages if name.rsplit(".", 1)[-1] == "test"] == []
