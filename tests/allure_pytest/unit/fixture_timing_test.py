from allure_commons import model2
from allure_pytest.listener import _FixtureTiming


def timing(start, stop):
    before = model2.TestBeforeResult(start=start, stop=stop)
    return _FixtureTiming(model2.TestResultContainer(befores=[before]))


def test_distinct_setup_times_need_no_adjustment():
    first = timing(100, 103)
    second = timing(103, 105)

    first.precede(second)

    assert first.offset == second.offset == 0


def test_nested_setup_can_start_before_the_outer_fixture_finishes():
    outer = timing(100, 105)
    inner = timing(101, 102)

    outer.precede(inner)

    assert outer.offset == inner.offset == 0
