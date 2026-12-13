"""Focused regression for non-finite measurements; no full-course suite replay."""
import unittest
from decimal import Decimal
from fractions import Fraction
from check_materials import active_minutes, elapsed_minutes


class NonFiniteMeasurementTests(unittest.TestCase):
    def test_nonfinite_phase_is_invalid(self):
        for value in (float('nan'), float('inf'), -float('inf'),
                      Decimal('NaN'), Decimal('sNaN'), Decimal('Infinity'),
                      Decimal('-Infinity'), True, False):
            with self.subTest(value=str(value)):
                self.assertIsNone(active_minutes('Yes', 1, [2, value, 3, 0, 1]))

    def test_nonfinite_timestamp_is_invalid(self):
        for value in (float('nan'), float('inf'), -float('inf'),
                      Decimal('NaN'), Decimal('sNaN'), Decimal('Infinity'),
                      Decimal('-Infinity'), True, False):
            for start, finish in ((value, 45000), (45000, value)):
                with self.subTest(start=str(start), finish=str(finish)):
                    self.assertIsNone(elapsed_minutes(start, finish))

    def test_overflow_does_not_become_duration(self):
        self.assertIsNone(active_minutes('Yes', 1, [1e308,1e308,0,0,0]))
        self.assertIsNone(elapsed_minutes(-1e308, 1e308))

    def test_finite_zero_and_fraction_preserved(self):
        self.assertEqual(active_minutes('Yes',1,[0]*5),0)
        self.assertEqual(active_minutes('Yes',1,[Fraction(1,2),0,0,0,0]),Fraction(1,2))
        self.assertEqual(active_minutes('Yes',1,[Decimal('0.5'),0,0,0,0]),Decimal('0.5'))
        self.assertEqual(elapsed_minutes(45000,Fraction(45000)+Fraction(30,1440)),30)


if __name__ == '__main__':
    unittest.main()
