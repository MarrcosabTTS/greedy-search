"""Gráficas de los resultados de búsqueda."""

import matplotlib.pyplot as plt
from matplotlib.figure import Figure


def plot_greedy_search_global(
    stations_needed: list[str],
    num_states_covered: list[int],
    gradients: list[int],
    covered_states: set[str],
    show: bool = True,
) -> Figure:
    """Grafica estados nuevos por estación y el total acumulado."""
    figure, axis = plt.subplots(figsize=(12, 6))
    positions = range(len(stations_needed))

    bars = axis.bar(
        positions,
        gradients,
        color="mediumseagreen",
        label="Estados objetivo nuevos",
    )
    axis.set_xlabel("Estación seleccionada")
    axis.set_ylabel("Estados nuevos cubiertos")
    axis.set_xticks(list(positions), stations_needed, rotation=45, ha="right")

    total_axis = axis.twinx()
    line = total_axis.plot(
        list(positions),
        num_states_covered,
        color="darkorange",
        marker="D",
        label="Total acumulado",
    )
    total_axis.set_ylabel("Estados objetivo cubiertos")

    axis.set_title(
        f"Progreso de cobertura en el este de EE. UU. "
        f"({len(covered_states)} estados)"
    )
    axis.legend([bars, line[0]], ["Estados objetivo nuevos", "Total acumulado"])
    figure.tight_layout()

    if show:
        plt.show()

    return figure


def plot_greedy_search_local(
    num_uncovered_states: list[int],
    show: bool = True,
) -> Figure:
    """Grafica los estados sin cubrir en cada intento aleatorio."""
    figure, axis = plt.subplots(figsize=(10, 6))
    positions = list(range(1, len(num_uncovered_states) + 1))
    colors = [
        "seagreen" if uncovered == 0 else "mediumpurple"
        for uncovered in num_uncovered_states
    ]

    axis.bar(positions, num_uncovered_states, color=colors)
    if num_uncovered_states:
        average = sum(num_uncovered_states) / len(num_uncovered_states)
        axis.axhline(
            average,
            color="darkorange",
            linestyle="--",
            label=f"Media: {average:.2f}",
        )
        axis.legend()

    axis.set_title("Cobertura obtenida en intentos aleatorios")
    axis.set_xlabel("Intento")
    axis.set_ylabel("Estados sin cubrir")
    figure.tight_layout()

    if show:
        plt.show()

    return figure