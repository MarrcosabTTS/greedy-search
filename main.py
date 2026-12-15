"""Punto de entrada del proyecto."""

from itertools import combinations

from src.greedy_search.data import needed_states, stations
from src.greedy_search import (
    count_full_coverage_attempts,
    greedy_search_global,
    greedy_search_local,
)
from src.greedy_search.plot import plot_greedy_search_global, plot_greedy_search_local


def find_optimal_station_count(
    stations: dict[str, set[str]],
    needed_states: set[str],
) -> int | None:
    """Busca por fuerza bruta la menor cantidad de estaciones que da cobertura."""
    station_names = list(stations)

    for count in range(len(station_names) + 1):
        for selection in combinations(station_names, count):
            covered_states: set[str] = set()
            for station in selection:
                covered_states.update(stations[station])

            if needed_states <= covered_states:
                return count

    return None



if __name__ == "__main__":
    pass
