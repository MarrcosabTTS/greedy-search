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


def main() -> None:
    """Ejecuta ambos experimentos e imprime sus resultados."""
    (
        stations_needed,
        num_states_covered,
        gradients,
        covered_states,
    ) = greedy_search_global(stations, needed_states)

    print("Búsqueda voraz global")
    print(f"Estaciones elegidas: {stations_needed}")
    print(f"Gradientes: {gradients}")
    print(f"Estados cubiertos: {len(covered_states)} de {len(needed_states)}")

    optimal_count = find_optimal_station_count(stations, needed_states)
    print(
        f"Comparación: greedy = {len(stations_needed)} estaciones; "
        f"óptimo = {optimal_count}."
    )
    plot_greedy_search_global(
        stations_needed,
        num_states_covered,
        gradients,
        covered_states,
    )

    num_uncovered_states = greedy_search_local(stations, needed_states)
    full_coverage = count_full_coverage_attempts(num_uncovered_states)
    print(
        f"Búsqueda local: {full_coverage} de {len(num_uncovered_states)} "
        "intentos alcanzaron cobertura total."
    )
    plot_greedy_search_local(num_uncovered_states)


if __name__ == "__main__":
    main()
