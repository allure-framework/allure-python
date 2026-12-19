import sys

import pytest
from hamcrest import assert_that
from tests.allure_pytest.pytest_runner import AllurePytestRunner

from allure_commons_test.report import has_test_case
from allure_commons_test.result import has_attachment, has_step


def test_concurrent_steps(allure_pytest_runner: AllurePytestRunner):
    """
    >>> import asyncio
    >>> import allure

    >>> async def branch(name):
    ...     with allure.step(name):
    ...         await asyncio.sleep(0)
    ...         allure.attach(name, name=name)
    ...         with allure.step(name + " child"):
    ...             await asyncio.sleep(0)

    >>> async def run():
    ...     with allure.step("parent"):
    ...         await asyncio.gather(branch("first"), branch("second"))
    ...         allure.attach("done", name="done")

    >>> def test_steps():
    ...     asyncio.run(run())
    """
    allure_results = allure_pytest_runner.run_docstring()

    assert_that(
        allure_results,
        has_test_case(
            "test_steps",
            has_step(
                "parent",
                has_step("first", has_attachment(name="first"), has_step("first child")),
                has_step("second", has_attachment(name="second"), has_step("second child")),
                has_attachment(name="done")
            )
        )
    )


@pytest.mark.skipif(sys.version_info < (3, 11), reason="asyncio.Runner requires Python 3.11")
def test_step_outside_runner(allure_pytest_runner: AllurePytestRunner):
    """
    >>> import asyncio
    >>> import allure

    >>> async def child():
    ...     allure.attach("inside", name="attachment")
    ...     with allure.step("child"):
    ...         pass

    >>> def test_steps():
    ...     with asyncio.Runner() as runner:
    ...         with allure.step("parent"):
    ...             runner.run(child())
    """
    allure_results = allure_pytest_runner.run_docstring()

    assert_that(
        allure_results,
        has_test_case("test_steps", has_step("parent", has_attachment(name="attachment"), has_step("child")))
    )
