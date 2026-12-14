"""Datos de la variante de cobertura de radio en el este de EE. UU."""

needed_states: set[str] = {
    "me",
    "nh",
    "vt",
    "ma",
    "ct",
    "ri",
    "ny",
    "pa",
    "nj",
    "de",
    "md",
    "va",
    "nc",
    "sc",
    "ga",
    "fl",
    "ky",
    "tn",
}

stations: dict[str, set[str]] = {
    "WAtlas": {"me", "nh", "vt", "ma", "ct", "de", "md", "va", "nc", "sc"},
    "WBeacon": {"me", "nh", "vt", "ma", "ct", "ri", "ny", "pa", "nj"},
    "WCedar": {"de", "md", "va", "nc", "sc", "ga", "fl", "ky", "tn"},
    "WDawn": {"me", "nh", "vt", "ma"},
    "WEcho": {"ct", "ri", "ny", "pa"},
    "WFable": {"nj", "me", "ri"},
    "WGrove": {"de", "md", "va", "nc"},
    "WHarbor": {"sc", "ga", "fl", "ky"},
    "WIris": {"tn", "de", "md"},
    "WJuniper": {"ny", "pa", "nj", "ct"},
    "WKite": {"va", "nc", "sc"},
    "WLumen": {"ga", "fl", "ky", "tn"},
    "WMeadow": {"vt", "ma", "ct", "ri", "ny"},
    "WNorth": {"nh", "vt", "ma"},
    "WOak": {"pa", "nj", "de"},
}

# La búsqueda voraz selecciona 3 estaciones; el óptimo es 2 (WBeacon y WCedar).