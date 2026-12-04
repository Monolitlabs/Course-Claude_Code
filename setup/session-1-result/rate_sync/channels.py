"""Builds the row each channel partner expects."""

from . import rates

SERVICE_CHARGE_PERCENT = 10
RESORT_CODES = {"Lotus Bay": "LTB", "Jade Cove": "JDC"}


def min_stay(day, seasons):
    """Peak nights need a stay of three nights or more."""
    season = rates.season_for(day, seasons)
    return 3 if season is not None and season.name == "peak" else 1


def allotment(rooms_available, holdback):
    """Rooms we let a partner sell. We keep some back for direct sales."""
    return max(0, rooms_available - holdback)


def voyago_row(resort, room_type, day, rate, rooms_available, seasons, settings):
    """Voyago takes the rate with the service charge included."""
    gross = rate * (100 + SERVICE_CHARGE_PERCENT) / 100
    return {
        "hotel": RESORT_CODES[resort],
        "room": room_type,
        "date": day.isoformat(),
        "rate": round(gross, 2),
        "currency": "USD",
        "available": allotment(rooms_available, settings["holdback"]),
        "min_stay": min_stay(day, seasons),
    }


def tripnest_row(resort, room_type, day, rate, rooms_available, seasons, settings):
    """TripNest takes the rate without the service charge."""
    return {
        "property_id": RESORT_CODES[resort],
        "room_type": room_type.upper().replace(" ", "_"),
        "night": day.isoformat(),
        "net_rate": rate,
        "allotment": allotment(rooms_available, settings["holdback"]),
        "min_nights": min_stay(day, seasons),
    }


BUILDERS = {"voyago": voyago_row, "tripnest": tripnest_row}
