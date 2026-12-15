import pytest

from src.greedy_search import find_best_station


@pytest.mark.find_best_station
def test_returns_station_with_most_new_states() -> None:
    stations = {
        "WOne": {"me", "nh"},
        "WTwo": {"vt", "ma", "ct"},
        "WThree": {"ri"},
    }

    assert find_best_station(stations, set()) == ("WTwo", 3)


@pytest.mark.find_best_station
def test_gradient_counts_only_uncovered_states() -> None:
    stations = {
        "WOne": {"me", "nh", "vt"},
        "WTwo": {"ma", "ct"},
    }

    assert find_best_station(stations, {"me", "nh"}) == ("WOne", 1)


@pytest.mark.find_best_station
def test_empty_dictionary_returns_none() -> None:
    assert find_best_station({}, set()) == (None, 0)


@pytest.mark.find_best_station
def test_zero_gradient_returns_none() -> None:
    stations = {"WOne": {"me"}, "WTwo": {"nh"}}

    assert find_best_station(stations, {"me", "nh"}) == (None, 0)