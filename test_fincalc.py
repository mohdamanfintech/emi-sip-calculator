import unittest

from fincalc import amortization_schedule, calculate_emi, calculate_sip


class EmiTests(unittest.TestCase):
    def test_known_value(self):
        # 5,00,000 at 9.5% for 5 years is about 10,500 per month
        self.assertAlmostEqual(calculate_emi(500000, 9.5, 5), 10500.0, delta=15)

    def test_zero_rate(self):
        self.assertAlmostEqual(calculate_emi(120000, 0, 1), 10000.0)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            calculate_emi(-1, 8, 5)

    def test_schedule_pays_off_loan(self):
        rows = amortization_schedule(300000, 10, 2)
        self.assertEqual(len(rows), 24)
        self.assertAlmostEqual(rows[-1][4], 0.0, places=4)


class SipTests(unittest.TestCase):
    def test_zero_rate(self):
        result = calculate_sip(1000, 0, 1)
        self.assertEqual(result["future_value"], 12000)
        self.assertEqual(result["gains"], 0)

    def test_growth(self):
        result = calculate_sip(5000, 12, 10)
        self.assertEqual(result["invested"], 600000)
        self.assertGreater(result["future_value"], result["invested"])

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            calculate_sip(0, 12, 10)


if __name__ == "__main__":
    unittest.main()
