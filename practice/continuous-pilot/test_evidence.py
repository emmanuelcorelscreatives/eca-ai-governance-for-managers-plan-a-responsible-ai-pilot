import unittest
from fractions import Fraction

from check_evidence import evaluate, load_cases


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.rows = load_cases()

    def test_all_preincident_numeric_gates_pass(self):
        result = evaluate(self.rows)
        self.assertEqual(sum(r['n'] for r in result.values()), 110)
        self.assertTrue(all(r['numeric_gate'] for r in result.values()))

    def test_total_pass_cannot_hide_group_failure(self):
        case = next(r for r in self.rows if r['case_id'] == 'offline-navigation-01')
        case['q1_pass'] = '0'
        result = evaluate(self.rows)['offline']
        self.assertEqual(result['total'], Fraction(9, 10))
        self.assertEqual(result['rates']['navigation'], Fraction(17, 20))
        self.assertFalse(result['numeric_gate'])

    def test_missing_score_not_zero(self):
        self.rows[0]['q1_pass'] = ''
        with self.assertRaisesRegex(ValueError, 'Q1'):
            evaluate(self.rows)

    def test_duplicate_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            evaluate(self.rows + [self.rows[0]])

    def test_insufficient_group_evidence(self):
        with self.assertRaisesRegex(ValueError, 'insufficient'):
            evaluate(self.rows[1:])

    def test_missing_effort_rejected(self):
        self.rows[0]['assisted_full_minutes'] = ''
        with self.assertRaisesRegex(ValueError, 'effort'):
            evaluate(self.rows)

    def test_effort_above_ceiling_does_not_pass(self):
        self.rows[0]['assisted_full_minutes'] = '9.01'
        self.assertFalse(evaluate(self.rows)['offline']['numeric_gate'])
