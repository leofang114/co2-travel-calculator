# Source: UK Government GHG Conversion Factors 2026 (DESNZ), full set
# Units: kg CO2e per km

EMISSION_FACTORS = {
    "Train": 0.03092, # National rail, per passenger-km
    "Car": 0.16591, # Average car, unknown fuel, per vehicle-km (assumes 1 person)
    "Plane": 0.22928, # Domestic flight, average passenger, with RF, per passenger-km
}

# Real journeys are longer than the straight-line distance.
# - Car: road routes are typically 1.1-1.5x the straight line;
#   1.2 is a common middle estimate.
# - Train: London-Edinburgh is ~630 km by rail vs ~534 km straight (~1.18).
# - Plane: 1.0, because the DESNZ flight factor already includes
#   an 8% uplift for indirect flight paths.
DETOUR_FACTORS = {
    "Train": 1.2,
    "Car": 1.2,
    "Plane": 1.0,
}


def travel_distance_km(straight_line_km, mode):
    """Estimate the distance actually travelled by a given mode."""
    return straight_line_km * DETOUR_FACTORS[mode]


def co2_kg(straight_line_km, mode):
    """kg CO2e for one person making this journey by the given mode."""
    return travel_distance_km(straight_line_km, mode) * EMISSION_FACTORS[mode]