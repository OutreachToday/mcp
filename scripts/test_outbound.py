import unittest

from outbound import capacity, compare


class AggregateChecks(unittest.TestCase):
    def test_followups(self):
        dates = ["2027-01-04", "2027-01-06", "2027-01-08"]
        days = {d: dict(capacity=100, committed=n, reserved=0)
                for d, n in zip(dates, [20, 85, 50])}
        plan = capacity(60, dates, days)
        self.assertEqual((plan["fits"], plan["defer"], plan["limiting_dates"]), (15, 45, dates[1:2]))
        self.assertEqual(capacity(60, dates + dates[1:2], days)["fits"], 7)
        days[dates[1]]["reserved"] = 16
        self.assertEqual(capacity(60, dates, days)["existing_deficits"], dates[1:2])
        self.assertEqual(capacity(60, dates, days)["fits"], 0)
        with self.assertRaises(KeyError):
            capacity(60, dates, {})
        with self.assertRaises(ValueError):
            capacity(-1, dates, days)

    def test_campaigns(self):
        a = dict(window="last_7_days", sent=50, replies=2)
        b = dict(window="last_7_days", sent=100, replies=3)
        self.assertEqual(compare(a, b)["replies"]["b_minus_a_pp"], "-1.00")
        self.assertIsNone(compare(a, b)["bounces"]["b_minus_a_pp"])
        self.assertIsNone(compare(a, dict(b, sent=0))["replies"]["b_minus_a_pp"])
        with self.assertRaises(ValueError):
            compare(a, dict(b, window="today"))
