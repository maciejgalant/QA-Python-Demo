def is_valid_latitude(lat: float) -> bool:
    """Check latitude in degrees, including both poles."""
    return -90 <= lat <= 90
