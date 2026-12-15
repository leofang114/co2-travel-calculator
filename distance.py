"""Great-circle distance between two points on the earth."""

import math

EARTH_RADIUS_KM = 6371.0


def haversine_km(point_a: tuple[float, float], point_b: tuple[float, float]) -> float:
    """Return the straight-line distance in km between two (latitude, longitude) points given in degrees."""
    lat1, lon1 = point_a
    lat2, lon2 = point_b

    # Trig functions in Python work in radians, not degrees
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return EARTH_RADIUS_KM * c