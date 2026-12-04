"""Verify the installed application and its shipped files.

These tests run with the existing health tests in the isolated installed
smoke suite documented in pyproject.toml.
"""

from importlib.metadata import distribution, files
from pathlib import Path

import pytest
import src.app as app_module

pytestmark = pytest.mark.installed


@pytest.mark.requirement(None)
@pytest.mark.id("TC-PACKAGE-001")
def test_the_application_comes_from_its_installed_package() -> None:
    """The health tests exercise the application from the installed distribution."""
    # Given the installed Sajelly distribution
    installed_app = distribution("sajelly").locate_file("src/app.py")

    # When the application module's loaded location is inspected
    assert app_module.__file__ is not None
    loaded_app = Path(app_module.__file__).resolve()

    # Then the loaded module belongs to the installed distribution
    assert loaded_app == Path(str(installed_app)).resolve(), loaded_app


@pytest.mark.requirement(None)
@pytest.mark.id("TC-PACKAGE-002")
def test_the_installed_application_leaves_its_tests_out() -> None:
    """No test code is shipped with the installed application."""
    # Given the installed Sajelly distribution
    # When its installed files are listed
    installed_files = files("sajelly")
    assert installed_files, "Sajelly's installed file manifest is missing"

    # Then no test directories, test modules or test fixtures are shipped
    test_files = [
        file
        for file in installed_files
        if "test" in file.parts
        or "tests" in file.parts
        or file.name.startswith("test_")
        or file.name.endswith("_test.py")
        or file.name == "conftest.py"
    ]
    assert not test_files, test_files
