"""Render the reviewed cfb-card-v1 snapshot. No ranking, pricing, or publication authority.

Run python3 scripts/cfb_card_pdf.py CARD.json OUTPUT.pdf with ReportLab installed.
The pages reproduce a dated decision, never a live refresh or renewal.
"""
import argparse
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from cfb_opportunity_card import decision_cutoff, assessment, parlay_counts, parlay_pairs, shared_selections, review_sections

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

CT = ZoneInfo("America/Chicago")
W, L, R = 426, 20, 406
INK, NAVY, GREEN = "#122B31", "#0C343B", "#066352"
PAPER, HAIR, QUIET = "#FAFAF6", "#CAD5D3", "#405B60"
MINT, AMBER = "#AEEACB", "#945000"
FONT, BOLD = "Helvetica", "Helvetica-Bold"
for family, regular, bold in [
        ("artifacts/inter/", "Inter_400Regular", "Inter_700Bold"),
        ("dejavu/", "DejaVuSans", "DejaVuSans-Bold")]:
    folder = Path("/usr/share/fonts/truetype") / family
    if all((folder / (f + ".ttf")).is_file() for f in (regular, bold)):
        FONT, BOLD = regular, bold
        for name in (FONT, BOLD):
            pdfmetrics.registerFont(TTFont(name, str(folder / (name + ".ttf"))))
        break

COLORS = {"BET": GREEN, "BET IF": "#175A84", "WATCH": AMBER,
          "PASS": "#6A4D51", "EXPIRED": "#86423E"}
LIVE = {"BET", "BET IF"}


def local(value):
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("All saved times must include a time zone")
    return stamp.astimezone(CT)


def stamp(value, same_day=False):
    t = local(value)
    prefix = "" if same_day else f"{t:%b} {t.day}, "
    return prefix + t.strftime("%I:%M %p").lstrip("0")


def price(n):
    if n is None:
        return "No quote"
    if not isinstance(n, int) or abs(n) < 100:
        raise ValueError("Expected American odds or null")
    return f"{n:+d}"


def width(s, size, bold=False):
    return pdfmetrics.stringWidth(s, BOLD if bold else FONT, size)


def lines(s, size, max_width, bold=False):
    result = []
    for word in str(s).split():
        if width(word, size, bold) > max_width:
            raise ValueError("Shorten unbroken card text: " + word[:25])
        if result and width(result[-1] + " " + word, size, bold) <= max_width:
            result[-1] += " " + word
        else:
            result.append(word)
    return result


class Page:
    """Top-down vector layout. Grow vertically instead of clipping market limits."""
    def __init__(self):
        self.ops = []

    def rect(self, x, y, w, h, color, radius=0):
        self.ops.append(("rect", x, y, w, h, color, radius))

    def txt(self, x, y, text, size=11, color=INK, bold=False, right=False, room=None):
        text = str(text)
        if room and width(text, size, bold) > room:
            size = room / width(text, 1, bold)
            if size < 9:
                raise ValueError("Shorten card label: " + text)
        w = width(text, size, bold)
        x -= w if right else 0
        if x < 0 or x + w > W + .1:
            raise ValueError("Out of bounds: " + text)
        self.ops.append(("text", x, y, text, size, color, bold))

    def para(self, x, y, text, size, color, bold=False, end=R):
        for row in lines(text, size, end - x, bold):
            self.txt(x, y + size, row, size, color, bold)
            y += size + 3
        return y

    def draw(self, c, height):
        c.setPageSize((W, height))
        c.setFillColor(HexColor(PAPER))
        c.rect(0, 0, W, height, stroke=0, fill=1)
        for kind, x, y, a, b, color, style in self.ops:
            c.setFillColor(HexColor(color))
            if kind == "rect":
                c.roundRect(x, height-y-b, a, b, style, fill=1, stroke=0)
            else:
                c.setFont(BOLD if style else FONT, b)
                c.drawString(x, height-y, a)
        c.showPage()


def masthead(p, card, page):
    title = card.get("title") or card["scope"]
    start = local(card["as_of"])
    p.rect(0, 0, W, 106, NAVY)
    p.rect(L, 16, 4, 11, MINT)
    p.txt(L + 10, 25, "CFB   /   " + title.upper(), 10, MINT, True, room=201)
    p.txt(R, 25, f"AS OF  {stamp(card['as_of'])} CT".upper(), 10, "#FFFFFF", True, True)
    p.txt(L, 58, "Singles" if page == 1 else ("Review" if page == 3 else "Parlays"), 28, "#FFFFFF", True)
    p.txt(R, 56, card.get("subtitle") or "", 13, "#FFFFFF", True, True, room=235)
    p.rect(L, 70, R-L, .6, "#456266")
    trip = date.fromisoformat(card["trip"]) if card.get("trip") else None
    p.txt(L, 92, ("Trip  " + trip.strftime("%a, %b ") + str(trip.day)) if trip else
          f"{start:%a, %b} {start.day}", 11.5, MINT, True)
    p.txt(R, 92, "First cutoff  " + stamp(decision_cutoff(card).isoformat()), 11.5, "#FFFFFF", True, True)
    return p.para(L, 116, card.get("notice", ""), 11.5, QUIET) + 10


def marker(p, x, top, state):
    color = COLORS[state]
    p.rect(x, top, 62, 19, color, 4)
    p.txt(x + (62-width(state, 9.5, True))/2, top + 13, state, 9.5, "#FFFFFF", True)


def section(p, top, title, details):
    p.rect(L, top, R-L, 24, "#E3ECE8", 3)
    p.txt(L+7, top+16, title, 10, GREEN, True, room=215)
    p.txt(R-7, top+16, details, 10, GREEN, True, True, room=150)
    return top + 24


def leg_expiry(row, card):
    exp = min(local(row["expires"]), local(card["deadline"]), local(row["kickoff"]))
    return exp


def expiry_text(t):
    return stamp(t.isoformat())


def target(s):
    """Distinguish a requested points threshold from a weaker market print."""
    market, line, limit = s["market"], s["line"], s.get("limit")
    if (market in {"spread", "under", "over"} and limit is not None and line is not None
            and (line > limit if market == "over" else line < limit)):
        if market == "spread":
            team = s["teams"][int(s["side"] == "home")]
            return f"{team} {limit:+g}", f"{line:+g}"
        return f"{market.title()} {limit:g}", f"{line:g}"
    return s["pick"], ""


def single(p, top, s, card, alternate=False, compact=False):
    state = s["status"]
    exp = leg_expiry(s, card)
    if state in LIVE and (exp <= local(card["as_of"]) or s["price"] is None):
        raise ValueError("Invalid active single at snapshot: " + s["id"])
    rank = s["rank"]
    x = 52
    if alternate:
        p.txt(L, top+20, "ALT", 10, QUIET, True)
    elif rank <= 3:
        p.rect(L, top+6, 24, 23, NAVY, 5)
        p.txt(L+4.5, top+22, f"{rank:02d}", 12, MINT, True)
    else:
        p.txt(L+4, top+22, f"{rank:02d}", 12, QUIET, True)
    marker(p, R-62, top+8, state)
    label = s["pick"]
    last = price(s["price"])
    p.txt(R-70, top+22, last, 11, QUIET, True, True)
    end = R-80-width(last, 11, True)
    fit = (end-x) / max(width(label, 1, True), 1)
    y = p.para(x, top+6, label, min(fit, 14.5) if fit >= 12 else 14.5,
               INK, True, end)
    teams = " vs ".join(s["teams"])
    y = p.para(x, y+2, teams + "   /   " + stamp(s["kickoff"]), 10.5, QUIET)
    limit = s.get("window") or "No verified window"
    detail = ("No playable window yet" if limit == "No limit yet" else
              "Window   /   " + limit.replace(" or better at ", " or better, odds "))
    y = p.para(x, y+2, detail, 11.5, GREEN if state in LIVE else INK, True)
    y = p.para(x, y+1, assessment(s) + " / " + str(s.get("official", "unverified")), 10.8, QUIET)
    if s.get("risk"):
        y = p.para(x, y+1, s["risk"], 10.8, QUIET)
    if not compact:
        y = p.para(x, y+1, "Quote cutoff   " + expiry_text(exp), 10.5, QUIET)
    p.rect(L, y+7, R-L, .6, HAIR)
    return y + 8


def singles_page(card, main):
    p = Page()
    top = masthead(p, card, 1)
    cutoffs = {leg_expiry(s, card) for s in main}
    if len(cutoffs) == 1:
        suffix = "Quote cutoff  " + expiry_text(next(iter(cutoffs)))
    else:
        suffix = "All times CT"
    states = Counter(x["status"] for x in main)
    title = (f"{states['BET']} BET   /   {states['BET IF']} CONDITIONAL"
             if states['BET'] + states['BET IF'] else "WATCHLIST   /   NO ACTIVE BETS")
    y = section(p, top, title, suffix)
    for row in main:
        y = single(p, y, row, card, compact=len(cutoffs) == 1)
    if not main:
        y = p.para(L, y+15, "No ranked singles in this review.", 14, QUIET, True)
    return p, y


def checked_ticket(item, by_id, card):
    chosen = [by_id[i] for i in item["legs"]]
    if not 2 <= len(chosen) <= 5 or len({r["game_id"] for r in chosen}) != len(chosen):
        raise ValueError("Require two to five different games per ticket")
    state = item["status"]
    exp = min([local(item["expires"])] + [leg_expiry(s, card) for s in chosen])
    quoted = (item.get("price") is not None and item.get("book") and
              item.get("price_kind") == "BOOK_OFFER" and item.get("source"))
    if state in LIVE and (not quoted or exp <= local(card["as_of"]) or
                          any(s["status"] not in LIVE for s in chosen) or
                          (state == "BET" and any(s["status"] != "BET" for s in chosen))):
        raise ValueError("Cannot display an unsupported active parlay: " + item["id"])
    return chosen, state, exp, quoted


def parlay(p, top, item, by_id, card, repeated, letter):
    chosen, state, exp, quoted = checked_ticket(item, by_id, card)
    marker(p, R-62, top+8, state)
    p.txt(L, top+22, f"{letter}   /   {len(chosen)} legs", 13.5, INK, True)
    label = f"{item['book']}  {price(item['price'])}" if quoted else "No verified combined quote"
    p.txt(R-72, top+22, label, 10.5, QUIET, True, True, room=220)
    def leg_name(s):
        name = s["pick"] if quoted else target(s)[0]
        if s["market"] in ("over", "under") and s["teams"][0] not in name:
            name = " vs ".join(s["teams"]) + " " + name
        return name + ("*" if s["game_id"] in repeated else "")
    picks = "   /   ".join(leg_name(s) for s in chosen)
    y = p.para(L, top+28, picks, 12.5, INK, True)
    if item.get("note"):
        y = p.para(L, y+3, item["note"], 11, QUIET)
    info = "Earliest cutoff  " + expiry_text(exp)
    if item.get("floor") is not None:
        info += "     /     Minimum combined odds  " + price(item["floor"])
    y = p.para(L, y+3, info, 10.5, QUIET, True)
    p.rect(L, y+9, R-L, .6, HAIR)
    return y + 10


def parlays_page(card, by_id, alternates):
    p = Page()
    top = masthead(p, card, 2)
    tickets = card["parlays"][:5]
    repeated = {g for g, n in Counter(by_id[i]["game_id"] for t in tickets
                                     for i in t["legs"]).items() if n > 1}
    states = Counter(t["status"] for t in tickets)
    label = (f"{states['BET']} BET   /   {states['BET IF']} CONDITIONAL"
             if states['BET'] + states['BET IF'] else "NO ACTIVE PARLAYS")
    y = section(p, top, label, "One book per ticket")
    if tickets:
        for letter, item in zip("ABCDE", tickets):
            y = parlay(p, y, item, by_id, card, repeated, letter)
        for label in shared_selections(card):
            y = p.para(L, y+4, label, 10.8, QUIET)
        if repeated:
            y = p.para(L, y+8, "* Shared game across combinations.", 10.8, QUIET)
    else:
        y = p.para(L, y+14, "No qualifying combination was supplied.", 14, INK, True)
    if alternates:
        y = section(p, y+14, "ALTERNATE SINGLES", "Separate options")
        for s in alternates[:3]:
            y = single(p, y, s, card, alternate=True)
    y = section(p, y+14, "BEFORE PLACEMENT", "All times CT")
    y = p.para(L, y+10, "Confirm every leg at one sportsbook, the combined price and the earliest cutoff. Skip the ticket if any leg fails its terms.", 11.5, QUIET)
    return p, y


def paired_pages(card, by_id):
    """One page per available length. Singles and their alternatives stay together."""
    from cfb_opportunity_card import describe

    pairs = parlay_pairs(card)
    exact, games, count = parlay_counts(card, pairs)
    if not count:
        p = Page()
        y = masthead(p, card, 2)
        y = p.para(L, y+15, "NO PARLAY CLEARED", 23, INK, True)
        y = p.para(L, y+8, "No current combination meets all requirements. See the review for individual holds.", 14, QUIET)
        return [(p, y)]

    pages = []
    missing = ", ".join(str(n) for n, group in pairs.items() if not group)
    prior = {}
    for size, tickets in pairs.items():
        if not tickets:
            continue
        p = Page()
        y = masthead(p, card, 2)
        if missing and not pages:
            y = p.para(L, y, f"No cleared tickets for these leg counts — {missing}.", 12, QUIET) + 6
        shared = set()
        summary = "One ticket only"
        if len(tickets) == 2:
            shared = set.intersection(*({by_id[k]["game_id"] for k in t["legs"]} for t in tickets))
            summary = f"{len(shared)} shared game" + ("" if len(shared) == 1 else "s")
        y = section(p, y, f"{size} LEGS" + ("   /   HIGHER RISK" if size > 2 else ""), summary)
        for letter, item in zip("AB", tickets):
            chosen, state, exp, quoted = checked_ticket(item, by_id, card)
            if item.get("floor") is None or item["price"] < item["floor"]:
                raise ValueError("Missing or missed combined floor")
            y += 10
            p.rect(L, y, R-L, 36, COLORS[state])
            p.txt(L+9, y+24, f"Ticket {size}{letter}", 18, "#FFFFFF", True)
            p.txt(R-9, y+23, state, 15, "#FFFFFF", True, True)
            offer = f"{item['book']}  {price(item['price'])}    /    Minimum {price(item['floor'])}"
            y = p.para(L, y+42, offer, 13, INK, True)
            y = p.para(L, y+1, "Cutoff  " + expiry_text(exp) + " CT", 12, QUIET, True)
            ids = {s["game_id"] for s in chosen}
            contained = [k for k, gameset in prior.items() if gameset < ids]
            prior[f"{size}{letter}"] = ids
            if contained:
                y = p.para(L, y+2, "Includes every game from " + ", ".join(contained), 12, AMBER, True)
            if item.get("note"):
                y = p.para(L, y+3, item["note"], 12, QUIET)
            for number, s in enumerate(chosen, 1):
                gid, pick = s["game_id"], describe(s)
                repeats = exact[(gid, pick)]
                flags = []
                if gid in shared:
                    flags.append("A + B")
                if repeats > 1:
                    flags.append(f"Pick {repeats}/{count}")
                if games[gid] > repeats:
                    flags.append(f"Game {games[gid]}/{count}")
                p.rect(L, y+6, R-L, .6, HAIR)
                y += 12
                p.txt(L+1, y+17, str(number), 15, QUIET, True)
                badge = "   ".join(flags)
                room = width(badge, 11, True) + 9 if badge else 0
                p.txt(R, y+16, badge, 11, AMBER, True, True)
                y = p.para(L+23, y, pick, 17, INK, True, R-room)
                terms = f"{stamp(s['kickoff'])}   /   {price(s['price'])}   /   {s['window']}"
                y = p.para(L+23, y+1, terms, 11.5, QUIET)
        y = p.para(L, y+13, "Confirm every leg and the combined odds at one book before the cutoff. Skip if any condition fails.", 11.5, QUIET)
        pages.append((p, y))
    return pages


def render(card, destination):
    if card.get("schema") != "cfb-card-v1":
        raise ValueError("Expected a reviewed cfb-card-v1 snapshot")
    rows = card["singles"]
    by_id = {s["id"]: s for s in rows}
    if len(rows) != len(by_id):
        raise ValueError("Duplicate pick ID")
    main = sorted((s for s in rows if s.get("role") == "primary" and
                   s.get("rank") and 1 <= s["rank"] <= 10), key=lambda s: s["rank"])
    if len(set(s["rank"] for s in main)) != len(main):
        raise ValueError("Duplicate display rank")
    alternates = [s for s in rows if s.get("role") == "alternate"]
    if card.get("parlay_layout") == "pairs-v1":
        front, y = singles_page(card, main)
        if alternates:
            y = section(front, y+14, "ALTERNATE SINGLES", "Separate options")
            for row in alternates:
                y = single(front, y, row, card, alternate=True)
        for gid, reason in card.get("omitted", {}).items():
            y = front.para(L, y+5, f"{gid} / {reason}", 11, QUIET)
        pages = [(front, y)]
        pairs = parlay_pairs(card)
        if any(pairs.values()):
            pages.extend(paired_pages(card, by_id))
        else:
            y = front.para(L, y+10, "No parlay cleared. Research follows separately.", 12, AMBER, True)
            pages[0] = (front, y)
        reserves = [s for s in rows if s.get("role") == "reserve"]
        if reserves:
            p = Page()
            y = section(p, masthead(p, card, 1), "RESERVES", "Outside Top 10")
            for row in reserves:
                y = single(p, y, row, card)
            pages.append((p, y))
        for heading, body in review_sections(card, pairs):
            if heading in ("Checks / research", "Linked / research only") and pages[-1][1] < 690:
                p, y = pages.pop()
                y += 14
            else:
                p = Page()
                y = masthead(p, card, 3)
            y = section(p, y, heading, "Separate review")
            for line in body:
                title = heading.startswith("Research /") and line.startswith("R") and line[3:6] == " / "
                y = p.para(L, y+8, line, 14 if title else 12, GREEN if title else INK, title)
            pages.append((p, y))
    else:
        pages = [singles_page(card, main), parlays_page(card, by_id, alternates)]
    c = Canvas(str(destination), pageCompression=1, invariant=True)
    c.setTitle("CFB  /  " + (card.get("title") or card["scope"]))
    c.setAuthor("CFB Engine")
    for page_number, (p, end) in enumerate(pages, start=1):
        height = max(468, end + 63)
        p.rect(0, height-41, W, 41, NAVY)
        p.txt(L, height-16, "CENTRAL TIME    /    Recheck prices and lineups.", 10, "#FFFFFF", True)
        p.txt(R, height-16, f"{page_number}   /   {len(pages)}", 11, MINT, True, True)
        p.draw(c, height)
    c.save()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("card", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--exposure", type=Path, help="Same private reconciliation as the text view")
    cli.add_argument("--root", type=Path, default=Path("."))
    args = cli.parse_args()
    from cfb_opportunity_card import read, with_exposure
    card = read(args.card)
    if args.exposure:
        card = with_exposure(card, read(args.exposure), args.root)
    render(card, args.output)
