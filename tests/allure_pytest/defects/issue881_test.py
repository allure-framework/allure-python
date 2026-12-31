import allure
from allure_commons_test.report import AllureReport

from tests.allure_pytest.pytest_runner import AllurePytestRunner


@allure.issue("881", name="Issue 881")
def test_nested_pytest_session(allure_pytest_runner: AllurePytestRunner):
    """
    >>> import allure
    >>> import pytest

    >>> @pytest.fixture
    ... def resource():
    ...     yield 42

    >>> def test_child(resource):
    ...     assert resource == 42

    >>> def test_parent():
    ...     args = ["-p", "allure_pytest", "--alluredir", "child", __file__ + "::test_child"]
    ...     assert pytest.main(args) == 0
    ...     allure.dynamic.title("parent resumed")
    """
    allure_pytest_runner.in_memory = False
    parent = allure_pytest_runner.run_docstring("test_nested.py::test_parent", filename="test_nested.py")
    child = AllureReport(allure_pytest_runner.pytester.path / "child")

    assert [(t["name"], t["status"]) for t in parent.test_cases] == [("parent resumed", "passed")]
    assert [(t["name"], t["status"]) for t in child.test_cases] == [("test_child", "passed")]
    teardowns = [a for c in child.test_containers for a in c.get("afters", [])]
    assert [(a["name"], a["status"]) for a in teardowns] == [("resource::0", "passed")]
