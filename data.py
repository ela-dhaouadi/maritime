"""Données FICTIVES et illustratives (ordres de grandeur, à remplacer par des sources réelles)."""
SHIP = {"name": "MS Elyssa", "type": "paquebot", "draft": 8.8, "pax": 3200,
        "vmin": 12, "vmax": 22, "max_wave": 4.0}
PORTS = {  # lat, lon, profondeur (m)
    "La Goulette": (36.82, 10.31, 10.0), "Palerme": (38.13, 13.37, 12.0),
    "Civitavecchia": (42.09, 11.79, 15.0), "Marseille": (43.31, 5.34, 14.0),
    "Barcelone": (41.35, 2.17, 16.0)}

def V(nm, wave, *via):
    return {"nm": nm, "wave": wave, "via": list(via)}

# tronçon : départ, arrivée, heures disponibles (fenêtre d'escale), variantes (lat, lon)
LEGS = [
    {"id": "L1", "a": "La Goulette", "b": "Palerme", "hours": 14, "variants": {
        "Directe": V(175, 1.8, (37.2, 10.6), (38.25, 12.2)),
        "Abritée": V(195, 1.2, (37.3, 11.2), (37.9, 11.9), (38.3, 12.6))}},
    {"id": "L2", "a": "Palerme", "b": "Civitavecchia", "hours": 17, "variants": {
        "Directe": V(262, 2.3, (40.2, 12.6)),
        "Abritée": V(285, 1.6, (39.2, 14.0), (41.0, 12.7))}},
    {"id": "L3", "a": "Civitavecchia", "b": "Marseille", "hours": 24, "variants": {
        "Directe": V(335, 3.6, (42.4, 10.3), (43.15, 9.5)),
        "Abritée": V(375, 2.4, (42.4, 10.3), (43.2, 9.6), (44.0, 8.6), (43.2, 6.8), (42.95, 6.0))}},
    {"id": "L4", "a": "Marseille", "b": "Barcelone", "hours": 15, "variants": {
        "Directe": V(186, 4.3, (42.5, 3.9)),
        "Abritée": V(212, 2.9, (43.1, 4.2), (42.4, 3.4))}},
    {"id": "L5", "a": "Barcelone", "b": "La Goulette", "hours": 34, "variants": {
        "Directe": V(505, 2.6, (40.0, 4.8), (38.0, 8.6), (37.5, 10.2)),
        "Abritée": V(540, 1.9, (39.4, 3.6), (37.6, 7.8), (37.55, 10.0))}},
]
ZONES = {"Golfe du Lion": {"legs": ["L3", "L4"], "lat": 42.6, "lon": 4.6}}
REGS = [
    {"code": "MED-SOx-ECA", "label": "Zone ECA Méditerranée : soufre ≤ 0,10 %", "legs": ["L1", "L2", "L3", "L4", "L5"]},
    {"code": "VIT-COTE (fictive)", "label": "Approche de Marseille : vitesse ≤ 18 nœuds", "legs": ["L3", "L4"], "vmax": 18},
]
