"""Algoritmos de búsqueda para el problema de cobertura de estaciones."""

import random


def find_best_station(
    stations: dict[str, set[str]],
    covered_states: set[str],
) -> tuple[str | None, int]:
    """Devuelve la estación con mayor gradiente y su número de estados nuevos.

    En caso de empate, conserva la primera estación según el orden del diccionario.
    Devuelve (None, 0) si no hay estaciones o ninguna aporta estados nuevos.
    """
    best_station: str | None = None
    best_gradient = 0

    for station, station_states in stations.items():
        gradient = len(station_states - covered_states)
        if gradient > best_gradient:
            best_station = station
            best_gradient = gradient

    return best_station, best_gradient


def greedy_search_global(
    stations: dict[str, set[str]],
    needed_states: set[str],
) -> tuple[list[str], list[int], list[int], set[str]]:
    """Selecciona repetidamente la estación que más estados objetivo descubre.

    Lanza ValueError si las estaciones disponibles no pueden cubrir todos los
    estados objetivo. Así se evita un bucle infinito cuando no queda progreso.
    """
    stations_remaining = {
        station: station_states & needed_states
        for station, station_states in stations.items()
    }
    covered_states: set[str] = set()
    stations_needed: list[str] = []
    num_states_covered: list[int] = []
    gradients: list[int] = []

    while not needed_states <= covered_states:
        best_station, best_gradient = find_best_station(
            stations_remaining,
            covered_states,
        )
        if best_station is None or best_gradient == 0:
            raise ValueError(
                "No es posible cubrir todos los estados objetivo "
                "con las estaciones disponibles."
            )

        covered_states.update(stations_remaining[best_station])
        stations_needed.append(best_station)
        gradients.append(best_gradient)
        num_states_covered.append(len(covered_states))
        del stations_remaining[best_station]

    return stations_needed, num_states_covered, gradients, covered_states


def greedy_search_local(
    stations: dict[str, set[str]],
    needed_states: set[str],
    num_searches: int = 40,
    max_num_stations: int = 10,
    seed: int | None = None,
) -> list[int]:
    """Mide estados sin cubrir en selecciones aleatorias de estaciones."""
    if max_num_stations > len(stations):
        raise ValueError(
            "max_num_stations no puede superar el número de estaciones."
        )
    if max_num_stations < 0:
        raise ValueError("max_num_stations no puede ser negativo.")
    if num_searches < 0:
        raise ValueError("num_searches no puede ser negativo.")

    rng = random.Random(seed)
    station_names = list(stations)
    num_uncovered_states: list[int] = []

    for _ in range(num_searches):
        selected_stations = rng.sample(station_names, k=max_num_stations)
        covered_states: set[str] = set()

        for station in selected_stations:
            covered_states.update(stations[station])

        num_uncovered_states.append(len(needed_states - covered_states))

    return num_uncovered_states


def count_full_coverage_attempts(num_uncovered_states: list[int]) -> int:
    """Cuenta los intentos aleatorios que cubrieron todos los estados."""
    return sum(uncovered == 0 for uncovered in num_uncovered_states)