"""Nightly rates from base rates and seasons."""


def season_for(day, seasons):
    """Return the season a day falls in, or None. Both the first and the last day are in the season."""
    for season in seasons:
        if season.start <= day <= season.end:
            return season
    return None


def rate_for(resort, room_type, day, base_rates, seasons, default_percent):
    """Rate for one night in whole US dollars, before the service charge."""
    base = base_rates[resort][room_type]
    season = season_for(day, seasons)
    percent = season.percent if season else default_percent
    return (base * percent + 50) // 100
