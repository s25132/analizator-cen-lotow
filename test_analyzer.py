import unittest
from decimal import Decimal
from analyzer import HEADERS, daily_prices


class PricesTest(unittest.TestCase):
    def test_all_pairs_minimum_currency_and_gaps(self):
        source = [list(HEADERS),
                  ['2026-12-03', 'WMI-PFO', '2027-08-21', '100', 'PLN'],
                  ['2026-12-03', 'WMI-PFO', '2027-08-21', '90', 'PLN'],
                  ['2026-12-03', 'WAW-PFO', '2027-08-21', '200', 'PLN'],
                  ['2026-12-03', 'WMI-PFO', '2027-08-22', '300', 'PLN'],
                  ['2026-12-05', 'WMI-PFO', '2027-08-21', '1', 'EUR'],
                  ['2026-12-05', 'WAW-PFO', '2027-08-21', '210', 'PLN']]
        rows, warnings, labels = daily_prices(source)
        self.assertEqual(len(labels), 4)
        by_label = dict(zip(labels, rows[0][1:]))
        self.assertEqual(by_label['WMI-PFO · 2027-08-21'], Decimal('90'))
        self.assertEqual(by_label['WMI-PFO · 2027-08-22'], Decimal('300'))
        self.assertEqual(rows[0][-1], Decimal('590'))
        self.assertTrue(all(p is None for p in rows[1][1:]))
        self.assertIsNone(rows[2][-1])
        self.assertEqual(len(warnings), 2)


if __name__ == '__main__':
    unittest.main()
