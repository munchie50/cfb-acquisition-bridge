import unittest
from cfb_bowl_windows import compare, run

now='2026-12-17T01:16:00Z'
r=dict(game_id='1',pick='A',market='spread',line=-3,limit=-3,price=-112,reference=-110,
       quoted=now,deadline='2026-12-17T19:00:00Z',kickoff='2026-12-18T16:00:00Z',
       cleared=True,blocked=False)

class Tests(unittest.TestCase):
    def test_matrix(self):
        for change,want in [
            ({},'IN WINDOW'),(dict(line=-2.5),'IN WINDOW'),(dict(line=-3.5),'PASS'),
            (dict(line=14,limit=14.5,price=105),'PASS'),(dict(line=15,limit=14.5),'IN WINDOW'),
            (dict(market='over',line=37,limit=36.5),'PASS'),
            (dict(market='over',line=36.5,limit=36.5),'IN WINDOW'),
            (dict(market='under',line=67,limit=67.5),'PASS'),
            (dict(market='under',line=68,limit=67.5),'IN WINDOW'),
            (dict(price=-115),'IN WINDOW'),(dict(price=-116),'RECHECK'),
            (dict(hard_floor=-110),'PASS'),(dict(cleared=False),'RECHECK'),
            (dict(blocked=True),'PASS'),(dict(deadline=now),'PASS'),(dict(kickoff=now),'PASS'),
            (dict(quoted='2026-12-17T01:00:59Z'),'RECHECK'),(dict(price=None),'RECHECK'),
            (dict(line=None),'RECHECK'),(dict(market='ml'),'PASS'),
            (dict(market='parlay',legs_verified=True),'PASS'),(dict(market='parlay'),'RECHECK')]:
            with self.subTest(change=change):
                self.assertEqual(compare(r|change,now)['pilot'],want)
    def test_attribution(self):
        self.assertTrue(compare(r,now)['price_only'])
        self.assertFalse(compare(r|dict(cleared=False),now)['price_only'])
    def test_duplicates(self):
        with self.assertRaises(ValueError):
            run({'rows':[r,r]},now)
