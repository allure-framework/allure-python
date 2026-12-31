=========================
Add a link to a test case
=========================

There are two ways of adding a link to a test result:

#. Using gherkin tags
#. Dynamically in python code

--------------------------------
Using gherkin tags to add a link
--------------------------------

You can associate a link with a test by applying the
:code:`@allure.link.<name>:<URL>` tag to the scenario:

..  code:: gherkin
    :name: link-scenario-feature

    Feature: Allure link support
        @allure.link.report:https://qameta.io/allure-report/
        Scenario: Scenario with the link to the allure report website
            Given noop

A link can also be associated with any scenario in a feature by applying the tag
to the feature:

..  code:: gherkin
    :name: link-feature-feature

    @allure.link.homepage:https://qameta.io
    Feature: Allure link support
        Scenario: Scenario with the link to the homepage
            Given noop

        Scenario: Another scenario with the link to the homepage
            Given noop

A link to an issue or a test case can be added with :code:`@allure.issue:<URL>`
and :code:`@allure.tms:<URL>`:

..  code:: gherkin
    :name: specialized-links-feature

    Feature: Allure link support
        @allure.issue:https://github.com/allure-framework/allure-python/issues/1
        Scenario: Scenario associated with the issue
            Given noop

        @allure.tms:https://qameta.io/#features
        Scenario: Scenario associated with the TMS test case
            Given noop

Please, note, that no whitespaces are allowed in a gherkin tag. Make sure your
URLs are `properly encoded <https://www.rfc-editor.org/rfc/rfc3986#page-12>`_.

-----------------------------------
Using short identifiers for links
-----------------------------------

You can use short identifiers instead of full URLs by configuring link patterns
in :code:`behave.ini`:

..  code:: ini

    [behave.userdata]
    AllureFormatter.link_pattern = https://qameta.io/{}
    AllureFormatter.issue_pattern = https://github.com/allure-framework/allure-python/issues/{}
    AllureFormatter.tms_pattern = https://example.com/testcases/{}

The same settings can be passed on the command line, for example:

..  code:: shell

    behave -f allure_behave.formatter:AllureFormatter -o allure-results -D AllureFormatter.tms_pattern=https://example.com/testcases/{} ./features

The patterns are applied to tags on both features and scenarios:

..  code:: gherkin
    :name: tms-pattern-feature

    @allure.tms:TMS-1
    Feature: Allure TMS link patterns
        @allure.tms:TMS-2
        @allure.tms.named:TMS-3
        Scenario: Scenario with TMS identifiers
            Given noop

        @allure.tms:https://example.org/other-testcases/4
        @allure.issue:1
        @allure.link:allure-report
        Scenario: Scenario with a full TMS URL and other links
            Given noop

Full URLs in tags are left unchanged. Without a configured pattern, the tag value
is used as is.

The :code:`tms_pattern` also applies to test case links added dynamically:

..  code:: python
    :name: dynamic-tms-pattern-steps

    import allure
    from behave import given

    @given("noop")
    def step_impl(context):
        allure.dynamic.testcase("TMS-5")
        allure.dynamic.testcase("TMS-6", name="Named test case")


----------------------------
Providing a link dynamically
----------------------------

You may also create a link dynamically and associate it with a test case in
various places in your python code.

Example
^^^^^^^
Here we add two links dynamically: one from the :code:`before_scenario` hook and
another one from the step definition.

Feature file:
"""""""""""""

..  code:: gherkin
    :name: dynamic-links-feature

    Feature: Allure link support
        Scenario: Issue from the step definition and link from the hook
            Given a link is associated with this test case

Steps definition file:
""""""""""""""""""""""

..  code:: python
    :name: dynamic-links-steps

    import allure
    from behave import given

    @given("a link is associated with this test case")
    def step_impl(context):
        allure.dynamic.issue(
            "https://github.com/allure-framework/allure-python/issues/1",
            "Skip None and empty values in json"
        )

environment.py:
"""""""""""""""

..  code:: python
    :name: dynamic-links-hooks

    import allure

    def before_scenario(context, scenario):
        allure.dynamic.link(
            "https://qameta.io/allure-report/",
            name="Allure Report"
        )
