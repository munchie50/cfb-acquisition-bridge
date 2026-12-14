"""Prospective postseason date resolution, without changing regular-season profiles."""
from datetime import datetime
from zoneinfo import ZoneInfo

def kickoff_clock(day, month, date, clock, half, season=2026):
    """December belongs to season year; January to the following year."""
    if month not in ("Dec", "Jan"):
        raise ValueError("outside postseason calendar")
    year = season + (month == "Jan")
    local = datetime.strptime(f"{year} {month} {date} {clock}{half}", "%Y %b %d %I:%M%p").replace(tzinfo=ZoneInfo("America/New_York"))
    if local.strftime("%a") != day:
        raise ValueError("source weekday/date conflict")
    return local
