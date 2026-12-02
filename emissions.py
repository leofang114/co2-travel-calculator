# Source: UK Government GHG Conversion Factors 2026 (DESNZ), full set
# Units: kg CO2e per km

EMISSION_FACTORS = {
    "Train": 0.03092, # National rail, per passenger-km
    "Car": 0.16591, # Average car, unknown fuel, per vehicle-km (assumes 1 person)
    "Plane": 0.22928, # Domestic flight, average passenger, with RF, per passenger-km
}