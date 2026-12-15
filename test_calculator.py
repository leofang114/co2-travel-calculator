import pytest

from cities import CITIES
from distance import haversine_km


def test_same_point_is_zero():
    assert haversine_km(CITIES["London"], CITIES["London"]) == 0


def test_london_edinburgh_distance():
    # Known great-circle distance is about 534 km
    assert haversine_km(CITIES["London"], CITIES["Edinburgh"]) == pytest.approx(534, abs=5)


def test_distance_is_symmetric():
    a, b = CITIES["Bristol"], CITIES["Newcastle"]
    assert haversine_km(a, b) == pytest.approx(haversine_km(b, a))