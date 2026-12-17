"""Verify the installed application and its package contents."""

from pathlib import Path

import pytest
import src.app as app_module


@pytest.mark.requirement(None)
@pytest.mark.id("TC-PACKAGE-001")
def test_the_application_comes_from_its_installed_package() -> None:
    """The tests exercise the installed application, not the checkout."""
    # Given the checkout's production directory
    checkout_src = Path(__file__).resolve().parents[1] / "src"

    # When the loaded application's location is inspected
    assert app_module.__file__ is not None
    # Resolve the directory, not the file: strict editable files can be links.
    package_dir = Path(app_module.__file__).parent.resolve()

    # Then Python did not import the application directly from the checkout
    assert not package_dir.is_relative_to(checkout_src), package_dir


@pytest.mark.requirement(None)
@pytest.mark.id("TC-PACKAGE-002")
def test_the_installed_application_leaves_its_tests_out() -> None:
    """No test code is exposed by the installed application package."""
    # Given the installed production package
    assert app_module.__file__ is not None
    package_dir = Path(app_module.__file__).parent

    # When its actual contents are inspected
    assert package_dir.is_dir(), package_dir
    package_paths = [path.relative_to(package_dir) for path in package_dir.rglob("*")]

    # Then no test directories, modules or conftest files are present
    test_paths = [
        path
        for path in package_paths
        if "test" in path.parts
        or "tests" in path.parts
        or path.name.startswith("test_")
        or path.name.endswith("_test.py")
        or path.name == "conftest.py"
    ]
    assert not test_paths, test_paths
