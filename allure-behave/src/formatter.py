from behave.model import ScenarioOutline
from behave.formatter.base import Formatter
import allure_commons
from allure_commons.logger import AllureFileLogger
from allure_behave.listener import AllureListener
from allure_commons.utils import get_testplan
from allure_behave.utils import is_planned_scenario


class AllureFormatter(Formatter):
    def __init__(self, stream_opener, config):
        super(AllureFormatter, self).__init__(stream_opener, config)

        self.listener = AllureListener(config)
        self.file_logger = AllureFileLogger(self.stream_opener.name)

        allure_commons.plugin_manager.register(self.listener)
        allure_commons.plugin_manager.register(self.file_logger)

        self.testplan = get_testplan()

    def uri(self, uri):
        self.listener.start_file()

    def feature(self, feature):
        # walk_scenarios also yields the scenarios nested in rules and outlines
        for scenario in feature.walk_scenarios(with_outlines=True):
            if not isinstance(scenario, ScenarioOutline):
                scenario.run = allure_commons.test(scenario.run, context={"scenario": scenario})
            is_planned_scenario(scenario, self.testplan)

    def step(self, step):
        self.listener.schedule_step(step)

    def match(self, match):
        self.listener.match_step(match)

    def result(self, result):
        self.listener.stop_behave_step(result)

    def eof(self):
        self.listener.stop_feature()

    def close(self):
        try:
            super().close()
        finally:
            for plugin in [self.file_logger, self.listener]:
                name = allure_commons.plugin_manager.get_name(plugin)
                if allure_commons.plugin_manager.has_plugin(name):
                    allure_commons.plugin_manager.unregister(name=name)

    def close_stream(self):
        self.listener.stop_session()
