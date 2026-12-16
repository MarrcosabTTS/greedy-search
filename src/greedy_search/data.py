"""Datos de la variante de cobertura de radio en el este de EE. UU."""

needed_states: set[str] = {
    "me", "nh", "vt", "ma", "ct", "ri", "ny", "pa", "nj",
    "de", "md", "va", "nc", "sc", "ga", "fl", "ky", "tn",
}

stations: dict[str, set[str]] = {
    "WAtlas": {"ct", "de", "fl", "ga", "ky", "nh", "nj", "ny", "pa", "ri"},
    "WBeacon": {"ct", "de", "fl", "ga", "ky", "ma", "md", "me", "nc"},
    "WCedar": {"nh", "nj", "ny", "pa", "ri", "sc", "tn", "va", "vt"},
    "WDawn": {"ma", "md", "me", "sc", "tn"},
    "WEcho": {"ct", "de"},
    "WFable": {"fl", "ga"},
    "WGrove": {"nh", "nj"},
    "WHarbor": {"ny", "pa"},
    "WIris": {"ky", "ri"},
    "WJuniper": {"ma", "sc"},
    "WKite": {"nc", "vt"},
    "WLumen": {"md", "tn"},
    "WMeadow": {"md"},
    "WNorth": {"tn"},
    "WOak": {"nc"},
}

# La búsqueda voraz selecciona 4 estaciones; el óptimo es 2 (WBeacon y WCedar).