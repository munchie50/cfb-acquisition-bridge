import unittest
from cfb_postseason_calendar import kickoff_clock

class PostseasonClockTests(unittest.TestCase):
    def test_december(self):
        self.assertEqual(kickoff_clock("Tue","Dec","15","5:30","pm").isoformat(),"2026-12-15T17:30:00-05:00")
    def test_january(self):
        self.assertEqual(kickoff_clock("Fri","Jan","1","12:00","pm").isoformat(),"2027-01-01T12:00:00-05:00")
    def test_wrong_weekday(self):
        with self.assertRaises(ValueError):
            kickoff_clock("Thu","Jan","1","12:00","pm")
    def test_outside_scope(self):
        with self.assertRaises(ValueError):
            kickoff_clock("Mon","Nov","30","12:00","pm")

if __name__ == "__main__":
    unittest.main()
