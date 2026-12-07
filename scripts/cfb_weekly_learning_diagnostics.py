"""Weekly QA diagnostics. All clocks are source-evidenced, timezone-aware ISO strings."""
from datetime import datetime


def clock(value):
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.utcoffset() is None:
        raise ValueError("timestamp requires an offset")
    return instant


def evidence_timing(observed_by, deadline, earlier_cutoff=None, published_at=None):
    """A late retrieval alone cannot prove the source was first available late."""
    limit = clock(deadline)
    if earlier_cutoff:
        limit = min(limit, clock(earlier_cutoff))
    if published_at and observed_by and clock(published_at) > clock(observed_by):
        raise ValueError("publication follows its claimed observation")
    if published_at and clock(published_at) > limit:
        return "published after cutoff"
    if observed_by and clock(observed_by) <= limit:
        return "observed by cutoff"
    if observed_by:
        return "observed after cutoff; pre-cutoff observation unverified"
    return "observation unknown"


def forecast_errors(home_margin, total, away_final, home_final):
    margin_error = home_margin - (home_final - away_final)
    total_error = total - (away_final + home_final)
    return margin_error, abs(margin_error), total_error, abs(total_error)
