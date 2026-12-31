""" ./allure-behave/examples/link.rst """

from tests.allure_behave.behave_runner import AllureBehaveRunner
from hamcrest import assert_that, all_of
from allure_commons_test.report import has_test_case
from allure_commons_test.result import with_status
from allure_commons_test.result import has_link
from allure_commons_test.result import has_issue_link
from allure_commons_test.result import has_test_case_link


def test_link_on_scenario_level(behave_runner: AllureBehaveRunner):
    behave_runner.run_behave(
        feature_rst_ids=["link-scenario-feature"],
        step_literals=["given('noop')(lambda c:None)"]
    )
    assert_that(
        behave_runner.allure_results,
        has_test_case(
            "Scenario with the link to the allure report website",
            with_status("passed"),
            has_link("https://qameta.io/allure-report/", "link", "report")
        )
    )


def test_link_on_feature_level(behave_runner: AllureBehaveRunner):
    behave_runner.run_behave(
        feature_rst_ids=["link-feature-feature"],
        step_literals=["given('noop')(lambda c:None)"]
    )
    assert_that(
        behave_runner.allure_results,
        all_of(
            has_test_case(
                "Scenario with the link to the homepage",
                with_status("passed"),
                has_link("https://qameta.io", "link", "homepage")
            ),
            has_test_case(
                "Another scenario with the link to the homepage",
                with_status("passed"),
                has_link("https://qameta.io", "link", "homepage")
            )
        )
    )


def test_specialized_links(behave_runner: AllureBehaveRunner):
    behave_runner.run_behave(
        feature_rst_ids=["specialized-links-feature"],
        step_literals=["given('noop')(lambda c:None)"]
    )
    assert_that(
        behave_runner.allure_results,
        all_of(
            has_test_case(
                "Scenario associated with the issue",
                with_status("passed"),
                has_issue_link(
                    "https://github.com/allure-framework/allure-python/issues/1",
                    "https://github.com/allure-framework/allure-python/issues/1"
                )
            ),
            has_test_case(
                "Scenario associated with the TMS test case",
                with_status("passed"),
                has_test_case_link(
                    "https://qameta.io/#features",
                    "https://qameta.io/#features"
                )
            )
        )
    )


def test_dynamic_links(behave_runner: AllureBehaveRunner):
    behave_runner.run_behave(
        feature_rst_ids=["dynamic-links-feature"],
        step_rst_ids=["dynamic-links-steps"],
        environment_rst_id="dynamic-links-hooks"
    )
    assert_that(
        behave_runner.allure_results,
        has_test_case(
            "Issue from the step definition and link from the hook",
            with_status("passed"),
            has_issue_link(
                "https://github.com/allure-framework/allure-python/issues/1",
                "Skip None and empty values in json"
            ),
            has_link(
                "https://qameta.io/allure-report/",
                "link",
                "Allure Report"
            )
        )
    )


def test_tms_pattern(behave_runner: AllureBehaveRunner):
    behave_runner.run_behave(
        feature_rst_ids=["tms-pattern-feature"],
        step_literals=["given('noop')(lambda c:None)"],
        options=[
            "-D", "AllureFormatter.tms_pattern=https://example.com/testcases/{}",
            "-D", "AllureFormatter.issue_pattern=https://github.com/allure-framework/allure-python/issues/{}",
            "-D", "AllureFormatter.link_pattern=https://qameta.io/{}"
        ]
    )
    assert_that(
        behave_runner.allure_results,
        all_of(
            has_test_case(
                "Scenario with TMS identifiers",
                with_status("passed"),
                has_test_case_link(
                    "https://example.com/testcases/TMS-1",
                    "https://example.com/testcases/TMS-1"
                ),
                has_test_case_link(
                    "https://example.com/testcases/TMS-2",
                    "https://example.com/testcases/TMS-2"
                ),
                has_test_case_link("https://example.com/testcases/TMS-3", "named")
            ),
            has_test_case(
                "Scenario with a full TMS URL and other links",
                with_status("passed"),
                has_test_case_link("https://example.com/testcases/TMS-1"),
                has_test_case_link("https://example.org/other-testcases/4"),
                has_issue_link("https://github.com/allure-framework/allure-python/issues/1"),
                has_link("https://qameta.io/allure-report", "link")
            )
        )
    )


def test_tms_links_without_pattern(behave_runner: AllureBehaveRunner):
    behave_runner.run_behave(
        feature_rst_ids=["tms-pattern-feature"],
        step_literals=["given('noop')(lambda c:None)"],
        options=[
            "-D", "AllureFormatter.issue_pattern=https://github.com/allure-framework/allure-python/issues/{}",
            "-D", "AllureFormatter.link_pattern=https://qameta.io/{}"
        ]
    )
    assert_that(
        behave_runner.allure_results,
        has_test_case(
            "Scenario with TMS identifiers",
            with_status("passed"),
            has_test_case_link("TMS-1"),
            has_test_case_link("TMS-2"),
            has_test_case_link("TMS-3", "named")
        )
    )


def test_dynamic_tms_pattern(behave_runner: AllureBehaveRunner):
    behave_runner.run_behave(
        feature_rst_ids=["link-scenario-feature"],
        step_rst_ids=["dynamic-tms-pattern-steps"],
        options=["-D", "AllureFormatter.tms_pattern=https://example.com/testcases/{}"]
    )
    assert_that(
        behave_runner.allure_results,
        has_test_case(
            "Scenario with the link to the allure report website",
            with_status("passed"),
            has_test_case_link(
                "https://example.com/testcases/TMS-5",
                "https://example.com/testcases/TMS-5"
            ),
            has_test_case_link("https://example.com/testcases/TMS-6", "Named test case")
        )
    )
