"""Read the maintenance rules from settings.cfg (key = value lines, # for comments)."""

import warnings

SETTINGS_FILE = "settings.cfg"

KNOWN_KEYS = {
    "service_interval_km",
    "warn_at_percent",
    "report_title",
    "history_file",
    "log_file",
    "mileage_unit",
}


def load_settings(path: str | None = None) -> dict[str, str]:
    """Return the known settings as strings, and warn about any line that cannot be used."""
    settings = {}
    with open(path or SETTINGS_FILE, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            # partition splits at the first "=" only, so a value may contain "=" itself.
            key, separator, value = line.partition("=")
            key = key.strip()
            if not separator or key not in KNOWN_KEYS:
                warnings.warn(f"settings: ignored line {line!r}", stacklevel=2)
                continue
            settings[key] = value.strip()
    return settings


def get_int(settings: dict[str, str], key: str, fallback: int) -> int:
    """Return a setting as a whole number, or fallback if it is missing or not a number."""
    try:
        return int(settings[key])
    except (KeyError, ValueError):
        return fallback
