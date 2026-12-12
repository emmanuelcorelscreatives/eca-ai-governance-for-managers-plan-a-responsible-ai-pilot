import unittest
from fractions import Fraction as F
from check_materials import active_minutes, elapsed_minutes, rubric20, segment


class RecordChecks(unittest.TestCase):
    def test_phase_unknown_not_partial_total(self):
        self.assertIsNone(active_minutes('Yes', 1, [2,None,3,0,1]))

    def test_explicit_zero(self):
        self.assertEqual(active_minutes('Yes',1,[0]*5),0)

    def test_negative_phase(self):
        self.assertIsNone(active_minutes('Yes',1,[2,-1,3,0,1]))

    def test_pending_and_excluded(self):
        self.assertIsNone(active_minutes('Yes',None,[1]*5))
        self.assertIsNone(active_minutes('No',1,[1]*5))

    def test_elapsed(self):
        self.assertEqual(elapsed_minutes(45000,F(45000)+F(30,1440)),30)
        for args in [(None,1),('date',1),(2,1)]:
            self.assertIsNone(elapsed_minutes(*args))

    def test_rubric_boundary_and_unknown(self):
        self.assertTrue(rubric20([2,1,2,2]))
        self.assertFalse(rubric20([2,2,0,2]))
        self.assertFalse(rubric20([2,0,2,2]))
        self.assertIsNone(rubric20([2,2,2,None]))

    def test_segment_unknown_is_not_zero(self):
        self.assertIsNone(segment(10,8,None))
        self.assertEqual(segment(10,8,0),0)

    def test_segment_invalid(self):
        for values in [(10,0,0),(10,8,9),(10,11,8),(-1,1,1),(10,1.5,1),(10,8,-1)]:
            self.assertIsNone(segment(*values))

    def test_fractional_minutes_not_fractional_case(self):
        self.assertEqual(segment(10,9,F('4.5'),minutes=True),F('.5'))
        self.assertIsNone(segment(10,9,F('4.5')))


if __name__=='__main__':
    unittest.main()
