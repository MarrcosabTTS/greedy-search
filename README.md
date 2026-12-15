# Greedy-search (cobertura de radio)

Este proyecto modela el problema de cobertura de conjuntos (*Set Covering*):
elegir el menor número posible de estaciones de radio para cubrir todos los
estados objetivo. La búsqueda voraz es rápida, pero no garantiza encontrar el
óptimo global.


## Mi variante

La región objetivo es el este de Estados Unidos. Quince estaciones con prefijo
`W` cubren 18 estados, desde Maine hasta Tennessee, con solapamientos entre
sus zonas de cobertura. El escenario propone promocionar el álbum ficticio
*Horizonte de cristal*, de la artista ficticia Mara Solís.

En estos datos, la búsqueda voraz elige 3 estaciones, mientras que la solución
óptima requiere 2: `WBeacon` y `WCedar`. Es un ejemplo de cómo una decisión
localmente mejor puede impedir obtener la solución global mínima.

## Requisitos previos

- Python 3.11 o superior.
- [uv](https://github.com/astral-sh/uv).
- Un backend gráfico interactivo para mostrar las gráficas:
  Tkinter o PyQt5. En Linux se puede instalar Tkinter con
  `sudo apt-get install -y python3-tk`, o instalar PyQt5 con `pip install PyQt5`.
  Para las pruebas se usa el backend `Agg`, que no necesita ventana.


## Instalación

Crea el proyecto con `uv init proyecto`, reemplaza el `pyproject.toml` generado
por el incluido aquí y añade los archivos de este proyecto. Después, ejecuta:

```bash
cd proyecto
uv add matplotlib
uv add --group dev pytest ruff
uv sync