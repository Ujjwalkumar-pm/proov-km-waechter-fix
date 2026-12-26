"""Unit helpers for the nightly fleet report."""

KM_PER_MILE = 1.609344


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles. The UK partner report depends on this."""
    return km / KM_PER_MILE
