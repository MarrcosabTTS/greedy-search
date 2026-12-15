import matplotlib

matplotlib.use("Agg", force=True)

import matplotlib.pyplot as plt
import pytest
from matplotlib.figure import Figure

from src.data import needed_states, stations
from src.greedy_search import (
    count_full_coverage_attempts,
    greedy_search_local,
)
from src.plot import plot_greedy_search_local


@pytest.mark.greedy_search_local
def test_returns_requested_number_of_results() -> None:
    results = greedy_search_local(
        stations,
        needed_states,
        num_searches=7,
        seed=10,
    )

    assert len(results) == 7


@pytest.mark.greedy_search_local
def test_uncovered_counts_are_within_valid_range() -> None:
    results = greedy_search_local(stations, needed_states, seed=10)

    assert all(0 <= count <= len(needed_states) for count in results)


@pytest.mark.greedy_search_local
def test_same_seed_produces_same_results() -> None:
    first = greedy_search_local(stations, needed_states, seed=21)
    second = greedy_search_local(stations, needed_states, seed=21)

    assert first == second


@pytest.mark.greedy_search_local
def test_rejects_more_stations_than_available() -> None:
    with pytest.raises(ValueError, match="no puede superar"):
        greedy_search_local(
            stations,
            needed_states,
            max_num_stations=len(stations) + 1,
        )


@pytest.mark.greedy_search_local
def test_counts_full_coverage_attempts() -> None:
    assert count_full_coverage_attempts([0, 2, 0, 1]) == 2


@pytest.mark.greedy_search_local
def test_plot_returns_figure_without_showing_window() -> None:
    figure = plot_greedy_search_local([3, 0, 1], show=False)

    assert isinstance(figure, Figure)
    plt.close(figure)