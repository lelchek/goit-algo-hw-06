central_edges = [
    ("Paddington", "NottingHillGate", {"weight": 3, "color": "red"}),
    ("NottingHillGate", "BondStreet", {"weight": 4, "color": "red"}),
    ("BondStreet", "OxfordCircus", {"weight": 2, "color": "red"}),
    ("OxfordCircus", "TottenhamCourtRoad", {"weight": 2, "color": "red"}),
    ("TottenhamCourtRoad", "Holborn", {"weight": 2, "color": "red"}),
    ("Holborn", "LiverpoolStreet", {"weight": 5, "color": "red"}),
]

piccadilly_edges = [
    ("GreenPark", "PiccadillyCircus", {"weight": 2, "color": "blue"}),
    ("PiccadillyCircus", "CharingCross", {"weight": 2, "color": "blue"}),
    ("GreenPark", "OxfordCircus", {"weight": 3, "color": "blue"}),
    ("GreenPark", "Victoria", {"weight": 3, "color": "blue"}),
    ("GreenPark", "Westminster", {"weight": 3, "color": "blue"}),
]

northern_edges = [
    ("Euston", "KingsCross", {"weight": 2, "color": "black"}),
    ("KingsCross", "Holborn", {"weight": 3, "color": "black"}),
    ("Holborn", "Bank", {"weight": 4, "color": "black"}),
    ("Bank", "LondonBridge", {"weight": 2, "color": "black"}),
]

thames_edges = [
    ("Victoria", "Westminster", {"weight": 3, "color": "green"}),
    ("Westminster", "Embankment", {"weight": 2, "color": "green"}),
    ("Embankment", "Temple", {"weight": 2, "color": "green"}),
    ("Temple", "Blackfriars", {"weight": 2, "color": "green"}),
    ("Blackfriars", "Bank", {"weight": 3, "color": "green"}),
    ("Bank", "TowerHill", {"weight": 3, "color": "green"}),
    ("LondonBridge", "TowerHill", {"weight": 4, "color": "green"}),
]

waterloo_edges = [
    ("Embankment", "Waterloo", {"weight": 2, "color": "purple"}),
    ("Waterloo", "Westminster", {"weight": 2, "color": "purple"}),
    ("Waterloo", "LondonBridge", {"weight": 4, "color": "purple"}),
    ("Waterloo", "Blackfriars", {"weight": 4, "color": "purple"}),
    ("CharingCross", "Embankment", {"weight": 1, "color": "purple"}),
    ("CharingCross", "TottenhamCourtRoad", {"weight": 3, "color": "purple"}),
]

bus_edges = [
    ("Paddington", "KingsCross", {"weight": 15, "color": "orange"}),
    ("KingsCross", "LiverpoolStreet", {"weight": 12, "color": "orange"}),
    ("Victoria", "LondonBridge", {"weight": 18, "color": "orange"}),
    ("LondonBridge", "TowerHill", {"weight": 6, "color": "orange"}),
]

edges = (
    central_edges
    + piccadilly_edges
    + northern_edges
    + thames_edges
    + waterloo_edges
    + bus_edges
)

pos = {
    "Paddington": (-6, 1),
    "NottingHillGate": (-5, 2),
    "BondStreet": (-3, 3),
    "OxfordCircus": (-1, 3),
    "TottenhamCourtRoad": (1, 3),
    "Holborn": (3, 3),
    "LiverpoolStreet": (6, 3),
    "Euston": (0, 5.5),
    "KingsCross": (2.2, 5),
    "GreenPark": (0, 2.2),
    "PiccadillyCircus": (1.8, 2.0),
    "CharingCross": (3.3, 1.8),
    "Victoria": (-2.8, 0.2),
    "Westminster": (0, 0.2),
    "Embankment": (2, 0.2),
    "Temple": (4, 0.2),
    "Blackfriars": (6, 0.2),
    "Bank": (6.2, 1.8),
    "LondonBridge": (8.4, 0.9),
    "TowerHill": (9.2, 1.8),
    "Waterloo": (2, -2),
}
