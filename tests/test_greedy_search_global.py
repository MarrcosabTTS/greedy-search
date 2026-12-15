import matplotlib

matplotlib.use("Agg", force=True)

import matplotlib.pyplot as plt
import pytest
from matplotlib.figure import Figure

from src.data import needed_states, stations
from src.greedy_search import greedy_search_global
from src.plot import plot_greedy_search_global


@pytest.mark.greedy_search_global
def test_result_covers_all_needed_states() -> None:
    _, _, _, covered_states = greedy_search_global(stations, needed_states)

    assert needed_states <= covered_states


@pytest.mark.greedy_search_global
def test_gradients_sum_to_number_of_needed_states() -> None:
    _, _, gradients, _ = greedy_search_global(stations, needed_states)

    assert sum(gradients) == len(needed_states)


@pytest.mark.greedy_search_global
def test_coverage_counts_increase_and_end_at_target_size() -> None:
    _, num_states_covered, _, _ = greedy_search_global(stations, needed_states)

    assert all(
        current > previous
        for previous, current in zip(
            num_states_covered,
            num_states_covered[1:],
        )
    )
    assert num_states_covered[-1] == len(needed_states)


@pytest.mark.greedy_search_global
def test_does_not_mutate_input_stations() -> None:
    input_stations = {
        name: states.copy()
        for name, states in stations.items()
    }
    original = {
        name: states.copy()
        for name, states in input_stations.items()
    }

    greedy_search_global(input_stations, needed_states)

    assert input_stations == original


@pytest.mark.greedy_search_global
def test_raises_error_when_coverage_is_impossible() -> None:
    with pytest.raises(ValueError, match="No es posible cubrir"):
        greedy_search_global({"WOne": {"me"}}, {"me", "nh"})


@pytest.mark.greedy_search_global
def test_book_example_selects_expected_stations() -> None:
    book_stations = {
        "kone": {"id", "nv", "ut"},
        "ktwo": {"wa", "id", "mt"},
        "kthree": {"or", "nv", "ca"},
        "kfour": {"nv", "ut"},
        "kfive": {"ca", "az"},
    }
    book_states = {"mt", "wa", "or", "id", "nv", "ut", "ca", "az"}

    selected, totals, gradients, covered = greedy_search_global(
        book_stations,
        book_states,
    )

    assert selected == ["kone", "ktwo", "kthree", "kfive"]
    assert sum(gradients) == len(book_states)
    assert totals[-1] == len(book_states)
    assert book_states <= covered


@pytest.mark.greedy_search_global
def test_plot_returns_figure_without_showing_window() -> None:
    selected, totals, gradients, covered = greedy_search_global(
        stations,
        needed_states,
    )

    figure = plot_greedy_search_global(
        selected,
        totals,
        gradients,
        covered,
        show=False,
    )

    assert isinstance(figure, Figure)
    plt.close(figure)