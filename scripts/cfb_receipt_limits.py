"""Evaluate a governed live conditional against its own terms and original expiry."""
from datetime import datetime


def conditional_status(review, observed, at):
    clock=lambda s: datetime.fromisoformat(s.replace("Z","+00:00"))
    expiry=min(clock(review["reconciliation_utc"]),clock(review["planning_cutoff_utc"]),
               clock(review["execution_window"]["end_utc"]))
    if at>=expiry:
        return "EXPIRED"
    limit=review["acceptable_number"]
    if (observed["game_id"],observed["market"],observed["selection"])!=(review["game_id"],limit["market"],limit["selection"]):
        raise ValueError("Offer belongs to another fixture or selection")
    if not observed.get("book") or observed.get("period")!="PREGAME_FULL_GAME":
        return "REVIEW_REQUIRED"
    if clock(observed["retrieved_at"])>at or (at-clock(observed["retrieved_at"])).total_seconds()>900:
        return "REVIEW_REQUIRED"
    if observed["price"] is None:
        return "REVIEW_REQUIRED"
    if observed["price"]<limit["minimum_price"]:
        return "OUTSIDE_TERMS"
    if limit["direction"]=="PRICE_ONLY":
        return "WITHIN_TERMS"
    if observed.get("line") is None:
        return "REVIEW_REQUIRED"
    if limit["direction"]=="AT_LEAST":
        return "WITHIN_TERMS" if observed["line"]>=limit["line"] else "OUTSIDE_TERMS"
    if limit["direction"]=="AT_MOST":
        return "WITHIN_TERMS" if observed["line"]<=limit["line"] else "OUTSIDE_TERMS"
    raise ValueError("Unsupported approved limit direction")
