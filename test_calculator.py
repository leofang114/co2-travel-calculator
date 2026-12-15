import pytest

from cities import CITIES
from distance import haversine_km
from emissions import co2_kg, travel_distance_km


def test_same_point_is_zero():
    assert haversine_km(CITIES["London"], CITIES["London"]) == 0


def test_london_edinburgh_distance():
    # Known great-circle distance is about 534 km
    assert haversine_km(CITIES["London"], CITIES["Edinburgh"]) == pytest.approx(534, abs=5)


def test_distance_is_symmetric():
    a, b = CITIES["Bristol"], CITIES["Newcastle"]
    assert haversine_km(a, b) == pytest.approx(haversine_km(b, a))

def test_detour_factors_applied():
    assert travel_distance_km(100, "Train") == pytest.approx(120)
    assert travel_distance_km(100, "Plane") == pytest.approx(100)


def test_train_beats_car_and_plane():
    km = haversine_km(CITIES["London"], CITIES["Edinburgh"])
    assert co2_kg(km, "Train") < co2_kg(km, "Car") < co2_kg(km, "Plane")