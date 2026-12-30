"""Offline, no ticket data. Run with PYTHONPATH=scripts from repository root."""
from copy import deepcopy
from pathlib import Path
import unittest

from cfb_opportunity_card import build, calendar_scope, clock, markdown, read, shared_selections
from cfb_opportunity_card import parlay_counts, parlay_pairs
from cfb_weekly_card_qa import grade

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / "evidence/run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_PUBLICATION.json"


def archive():
    # Three exact December 20 observations from the verified morning publication.
    games, picks = [], []
    refs = read(ROOT / "evidence/audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json")["rows"]
    offers = [
        ("401874413","under",[(10,-112),(None,290),(-9.5,-110),(None,-334),(54.5,-110),(54.5,-108)]),
        ("401874415","away_ml",[(-2,-111),(None,-128),(2.5,-114),(None,110),(45.5,-104),(45.5,-111)]),
        ("401874411","away_spread",[(9,-108),(None,270),(-7.5,-120),(None,-319),(49.5,-112),(50.5,-110)])]
    for gid,market,prices in offers:
        row = next(r for r in refs if r["game_id"] == gid)
        sides = "away_spread away_ml home_spread home_ml over under".split()
        games.append(dict(game_id=gid,teams=[row["away_team"],row["home_team"]],
                          kickoff=row["operational_kickoff_utc"],
                          screen=[dict(side=k,line=v,price=p) for k,(v,p) in zip(sides,prices)]))
        picks.append(dict(id=gid[-3:],game_id=gid,market=market,reviewed=True,risk="Recheck"))
    return dict(scope="Trip C replay",title="Trip C",subtitle="Retrospective QA",
                quoted="2026-12-20T16:39:11.190926Z",as_of=read(C)["at"],
                deadline="2026-12-20T21:00:00Z",source=dict(capture=read(C)["outputs"]["source"]["blob"]),
                notice="Replay only",games=games,picks=picks,parlays=[dict(
                    id="pair",legs=["413","415"],note="No verified combination")])


class CardTest(unittest.TestCase):
    def setUp(self):
        self.d = archive()

    def publish(self):
        return build(self.d, receipt=C, root=ROOT)

    def test_two_per_length_same_game_overlap_and_no_nesting(self):
        # A seven-game mix with the minimum shared games at every size.
        c = build(self.d)
        base = c["singles"][2]
        c["singles"] = [dict(base, id=k, game_id=k, pick=k + " +9", teams=[k, k+"2"],
                             status="BET") for k in "ABCDEFG"]
        def example(keys):
            return dict(c["parlays"][0], id=keys, legs=list(keys), status="BET",
                        price=300, floor=250, book="Fixture", price_kind="BOOK_OFFER",
                        source="test", note="Synthetic layout test")
        c["parlays"] = [example(s) for s in
                        ("AF", "BG", "AEG", "BCF", "ACDG", "BDEF", "ABCDE", "CDEFG")]
        before = deepcopy(c)
        pairs = parlay_pairs(c)
        self.assertEqual([len(v) for v in pairs.values()], [2]*4)
        self.assertEqual([len(set(a["legs"]) & set(b["legs"])) for a, b in pairs.values()],
                         [0, 0, 1, 3])
        self.assertEqual(set(parlay_counts(c, pairs)[1].values()), {4})
        self.assertIn("F +9 on 4 of 8", shared_selections(c))
        output = markdown(c)
        self.assertIn("**5B · BET**", output)
        self.assertNotIn("Shares all games", output)
        self.assertEqual(c, before)

    def test_mix_changes_games_and_preserves_holds(self):
        c = build(self.d)
        row = c["singles"][0]
        c["singles"] = [dict(row, id=k, game_id=k, teams=[k,k+"2"]) for k in "ABCDE"]
        c["singles"].append(dict(c["singles"][0], id="X", pick="Over 54.5", market="over"))
        c["parlays"] = [dict(id=s, legs=list(s), status="BET IF")
                        for s in ("AB", "XB", "AC", "DE", "BC", "ABC", "CDE")]
        c["parlays"][-1]["status"] = "WATCH"
        c["parlays"][-3]["status"] = "PASS"
        pairs = parlay_pairs(c)
        self.assertEqual([t["id"] for t in pairs[2]], ["AB", "DE"])
        self.assertEqual([t["id"] for t in pairs[3]], ["ABC"])
        self.assertEqual(pairs[5], [])
        c["parlays"] = c["parlays"][:2]
        self.assertEqual(len(parlay_pairs(c)[2]), 1)
        c["parlays"].append(dict(id="AX", legs=["A","X"], status="BET"))
        with self.assertRaises(ValueError):
            parlay_pairs(c)

    def test_no_cleared_combination_keeps_research_separate(self):
        c = build(self.d)
        self.assertEqual(c["parlay_layout"], "pairs-v1")
        self.assertFalse(shared_selections(c))
        self.assertIn("No parlay cleared", markdown(c))
        self.assertIn("No verified combination", markdown(c))

    def test_preferred_parlays_count_exact_selection(self):
        card = build(self.d)
        card.pop("parlay_layout")  # legacy snapshots used the first five
        card["singles"].append(dict(card["singles"][2], id="wash", side="home",
                                    pick="Washington -7.5", line=-7.5))
        card["parlays"] = [{"legs": legs} for legs in
                           (["413", "415"], ["413", "411"], ["415", "411"],
                            ["413", "415", "411"], ["415", "wash"], ["413", "wash"])]
        labels = shared_selections(card)
        self.assertIn(card["singles"][2]["pick"] + " on 3 of 5", labels)
        self.assertFalse(shared_selections(dict(card, parlays=[])))

    def test_verified_then_cutoff(self):
        card = self.publish()
        self.assertEqual([x["status"] for x in card["singles"]], ["BET IF"]*3)
        self.assertEqual(card["singles"][2]["floor"], -110)
        self.assertEqual(card["parlays"][0]["status"], "WATCH")
        self.assertIn("UTSA vs Air Force Under 54.5", markdown(card))
        self.assertEqual(grade(card,{})["groups"]["top3"]["results"], {"PENDING":3})
        self.d["as_of"] = "2026-12-20T17:00:00Z"
        self.assertEqual([x["status"] for x in self.publish()["singles"]], ["WATCH"]*3)
        self.d["as_of"] = "2026-12-20T19:00:00Z"
        self.assertEqual([x["status"] for x in self.publish()["singles"]], ["EXPIRED"]*3)

    def test_no_self_approval_wrong_side_departure(self):
        self.d["verified_publication"] = "self"
        self.assertTrue(all(x["status"] == "WATCH" for x in build(self.d)["singles"]))
        self.d["picks"][0]["market"] = "over"
        self.assertEqual(self.publish()["singles"][-1]["status"], "WATCH")
        self.d["departure"] = self.d["as_of"]
        self.assertTrue(all(x["status"] == "EXPIRED" for x in self.publish()["singles"]))

    def test_stricter_limit_and_bad_source(self):
        self.d["picks"][2].update(limit=9.5,floor=-115)
        r = self.publish()["singles"][-1]
        self.assertEqual((r["status"],r["limit"],r["floor"]), ("WATCH",9.5,-110))
        self.d["source"]["capture"] = "wrong"
        with self.assertRaises(ValueError):
            self.publish()

    def test_full_week_alternates_reserves_extra(self):
        d = self.d
        d.update(scope="Week",parlays=[])
        for n in range(4,22):
            g = deepcopy(d["games"][0])
            g.update(game_id=str(n),teams=[f"A{n}",f"B{n}"])
            d["games"].append(g)
            d["picks"].append(dict(game_id=str(n),id=str(n),market="home_ml",risk="Test"))
        d["picks"].append(dict(game_id="4",id="alt",market="away_spread",risk="Test"))
        d["games"][3]["screen"].append(dict(side="extra_first",line=1,price=-110,label="First half"))
        d["picks"].append(dict(game_id="4",id="half",market="extra_first",risk="Test"))
        c = build(d)
        a = grade(c, {})
        self.assertEqual([a["groups"][k]["rows"] for k in ("top3","top5","top10","reserve")],[3,5,10,10])
        self.assertEqual(sum(r["role"]=="alternate" for r in c["singles"]),2)
        self.assertEqual(a["by_market"]["extra_first"]["results"],{"UNSUPPORTED":1})

    def test_missing_market_and_combo(self):
        self.d["parlays"][0]["legs"] = ["413","413"]
        with self.assertRaises(ValueError):
            build(self.d)
        self.d["parlays"] = []
        self.d["games"][0]["screen"].pop(0)
        with self.assertRaises(ValueError):
            build(self.d)

    def test_trip_inventory(self):
        calendar = read(ROOT/"evidence/operational/bowls_2026/CARD_SCOPES_20261221.json")
        counts = {}
        for scope in ("D","E","Q","F","SF","Final"):
            view = calendar_scope(calendar,scope)
            counts[scope] = (len(view["games"]),len(view["pending"]))
            self.assertTrue(all(clock(g["kickoff"])>clock(view["deadline"]) for g in view["games"]))
        self.assertEqual(counts,dict(D=(5,0),E=(7,0),Q=(4,0),F=(8,0),SF=(0,2),Final=(0,1)))
        self.d.update(scope="D",trip="2026-12-23")
        with self.assertRaises(ValueError):
            build(self.d,calendar)

    def test_points_and_odds_are_separate(self):
        from cfb_opportunity_card import point_state
        self.d["picks"][0].update(limit=54.5)
        self.d["picks"][2].update(limit=9, floor=-105)
        card = build(self.d)
        self.assertEqual([(r["point_state"], r["price_state"]) for r in card["singles"]],
                         [("met", "unset"), ("N/A", "unset"), ("met", "miss")])
        self.assertTrue(all(not r["terms_met"] and r["status"] == "WATCH" for r in card["singles"]))
        self.assertIn("Points met / odds floor miss", markdown(card))
        for key, val, limit in [("over", 52, 51.5), ("under", 60, 60.5),
                                ("spread", -3.5, -3), ("spread", 2.5, 3)]:
            self.assertEqual(point_state(key, val, limit), "miss")
            self.assertEqual(point_state(key, limit, val), "met")

    def test_book_comparison_includes_price_miss_and_filters_late_quotes(self):
        from cfb_opportunity_card import point_review
        self.d["picks"][0].update(limit=54.5)
        self.d["picks"][2].update(limit=9, floor=-110)
        checks = self.d["source"]["book_checks"] = {}
        for game in self.d["games"]:
            checks[game["game_id"]] = dict(
                at=self.d["quoted"], url="fixture",
                rows=[["First", "+100", "-110", "+9 -115", "-9 -110", "54 -110", "55 -110"],
                      ["Other", "+105", "-110", "-1 -110", "+1 -110", "54 -110", "–"]])
        card = build(self.d)
        text = " ".join(point_review(card))
        self.assertIn("First / 2 games", text)
        self.assertIn("+9 -115 (price miss)", text)
        self.assertIn("under 55", text)
        self.assertIn("disagree on the favorite", text)
        self.assertNotIn("Other / 2 games", text)
        for at in ("2019-01-01T00:00:00Z", "2030-01-01T00:00:00Z"):
            for book in checks.values():
                book["at"] = at
            self.assertEqual(point_review(build(self.d)), [])

    def test_research_exposure_all_lengths_without_approval(self):
        c = build(self.d)
        base = c["singles"][2]
        c["singles"] = [dict(base, id=k, game_id=k, pick=k+" +9", teams=[k,k+"2"])
                        for k in "ABCDEFGH"]
        seq = ("AB", "CD", "EF", "ABC", "DEF", "ABCD", "EFGH", "ABCDE", "DFGH")
        c["parlays"] = [dict(c["parlays"][0], id=k, legs=list(k)) for k in seq]
        c["parlays"][-1]["restricted"] = True
        before = deepcopy(c)
        self.assertFalse(any(parlay_pairs(c).values()))
        groups = parlay_pairs(c, research=True)
        self.assertEqual([len(g) for g in groups.values()], [2, 2, 2, 1])
        text = markdown(c)
        self.assertIn("R5A /", text)
        self.assertIn("DFGH / WATCH / restricted", text)
        self.assertIn("Includes every game", text)
        self.assertEqual(c, before)
        c["singles"][0]["limit"] = 10
        self.assertFalse(any("A" in t["legs"] for g in parlay_pairs(c, research=True).values() for t in g))

    def test_reserves_cutoff_omissions_and_opposite_quotes(self):
        self.d["games"][0]["cutoff"] = "2026-12-20T18:00:00Z"
        self.d["picks"].pop()
        c = build(self.d)
        c["singles"][1].update(role="reserve", rank=11)
        m = markdown(c)
        self.assertIn("First decision cutoff Dec 20 12:00:00 CT", m)
        self.assertIn("401874411 / no ranked play", m)
        self.assertIn("11 |", m)
        self.assertIn("-7.5 (-120)", m)
        self.assertIn("Under 50.5 (-110)", m)

    def test_frozen_trip_visibility_and_pdf_parity(self):
        from cfb_opportunity_card import review_sections
        from tempfile import TemporaryDirectory
        try:
            import fitz
            from cfb_card_pdf import render
        except ImportError:
            self.skipTest("PDF inspection needs ReportLab and PyMuPDF")
        with TemporaryDirectory() as folder:
            for scope in ("E", "Q"):
                path = ROOT / f"evidence/operational/bowls_2026/CARD_{scope}_20261227T150724Z.json"
                card = read(path)
                original = deepcopy(card)
                dest = Path(folder) / f"{scope}.pdf"
                render(card, dest)
                with fitz.open(dest) as doc:
                    content = " ".join(" ".join(page.get_text() for page in doc).split())
                md = markdown(card)
                for title, rows in review_sections(card, parlay_pairs(card)):
                    for line in rows:
                        self.assertIn(" ".join(line.split()), content)
                        self.assertIn(line, md)
                if scope == "E":
                    for key in ("Caesars / 4 games", "+15.5 -113 (price miss)", "under 61.5",
                                "Army +1.5", "Houston +3.5", "pick 3/4", "R2A", "S2A"):
                        self.assertIn(key, content)
                self.assertEqual(original, card)

    def test_research_revisits_short_pairs_after_long_tickets(self):
        card = build(self.d)
        card["singles"] = [dict(card["singles"][2], game_id=k, id=k, teams=[k,k+"2"],
                                pick=k+" +9") for k in "ABCDEFGH"]
        card["parlays"] = [dict(card["parlays"][0], id=s, legs=list(s))
                           for s in ("AB","CD","EF","ABC","ADE","ABCG","ADEF","ABCGH","ADEFG")]
        pairs = parlay_pairs(card, research=True)
        self.assertEqual([len(v) for v in pairs.values()], [2,2,2,2])
        self.assertEqual({t["id"] for t in pairs[2]}, {"CD","EF"})
        counts = parlay_counts(card, pairs)
        self.assertEqual(counts[2], 8)
        self.assertEqual(counts[1]["A"], 6)
        self.assertIn("pick 6/8", markdown(card))


class ReviewControls(unittest.TestCase):
    def test_hold_flows_to_featured_and_linked_only_on_that_side(self):
        data = archive()
        data['picks'][0].update(confidence='Low', why='Tempo', other='Short fields',
                                change_reason='New absence', restricted=True)
        data['source']['cross_block'] = [dict(id='X', legs=['413', '411'])]
        before = deepcopy(data)
        card = build(data, receipt=C, root=ROOT)
        row = next(x for x in card['singles'] if x['id'] == '413')
        self.assertEqual(data, before)
        self.assertEqual(row['status'], 'WATCH')
        self.assertTrue(card['parlays'][0]['restricted'])
        self.assertTrue(card['source']['cross_block'][0]['restricted'])
        self.assertEqual(row['change_reason'], 'New absence')
        self.assertIn('Against / Short fields', markdown(card))
        self.assertIn('X / restricted', markdown(card))
        card['singles'] += [dict(row, id='alt', restricted=False, line=54),
                            dict(row, id='opp', restricted=False, market='over', side='over')]
        card['parlays'] = [dict(id=k, status='BET', legs=[k, '411']) for k in ('alt','opp')]
        self.assertEqual([p['id'] for p in parlay_pairs(card)[2]], ['opp'])
        for item in card['parlays']:
            item.update(status='WATCH', expires=row['expires'])
        self.assertTrue(all('alt' not in p['legs'] for p in parlay_pairs(card, research=True)[2]))

    def test_open_stakes_reconcile_and_count_once(self):
        from tempfile import TemporaryDirectory
        from cfb_ticket_intake import EXEC, MONEY, blob
        from cfb_opportunity_card import with_exposure
        card = build(archive())
        card['source']['cross_block'] = [dict(id='a', legs=['413','415']),
                                         dict(id='b', legs=['413','415','411'])]
        frozen = deepcopy(card)
        execution = ('| CFB_DEC20-01 | 0001 | 09:00 | Under 54.5 / Wyoming ML | +220 | $5.00 |\n'
                     '| CFB_DEC20-02 | 0002 | 09:01 | Wyoming ML | -120 | $10.00 |\n')
        money = ('Position · 2 open at $15.00 · $20.00 outside · $9.00 awaiting collection · '
                 '$44.00 estimated bankroll · 2 tickets at $15.00 turnover.')
        mapping = dict(execution_blob=blob(execution), money_blob=blob(money), tickets={
            'CFB_DEC20-01': [['401874413','Under 54.5'],['401874415','Wyoming ML']],
            'CFB_DEC20-02': [['401874415','Wyoming ML']]})
        with TemporaryDirectory() as dirname:
            root = Path(dirname)
            (root / EXEC).parent.mkdir(parents=True)
            (root / EXEC).write_text(execution)
            (root / MONEY).write_text(money)
            result = markdown(with_exposure(card, mapping, root))
            self.assertEqual(card, frozen)
            self.assertIn('2 games / 2 distinct tickets / $15.00', result)
            self.assertIn('Wyoming ML / 2 open / $15.00', result)
            self.assertIn('1 of 2 contain a shorter mix', result)
            self.assertIn('2 of 2 repeat an open game', result)
            self.assertIn('$9.00 awaiting collection', result)
            self.assertIn('unverified', markdown(card))
            for bad in (dict(mapping, money_blob='stale'), dict(mapping, tickets={})):
                with self.assertRaises(ValueError):
                    with_exposure(card, bad, root)
            bad = deepcopy(mapping)
            bad['tickets']['CFB_DEC20-01'][0][1] = 'Under 54'
            with self.assertRaises(ValueError):
                with_exposure(card, bad, root)
            changed = execution.replace('$10.00', '$11.00')
            (root / EXEC).write_text(changed)
            with self.assertRaises(ValueError):
                with_exposure(card, dict(mapping, execution_blob=blob(changed)), root)
