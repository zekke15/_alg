"""自動化測試；AI 使用：ChatGPT 協助產生，測試結果由 unittest 執行驗證。"""
import contextlib
import io
import unittest

from automata import anbn, even_zeros
from sat_demo import assignments, satisfies, run_case


class TestDFA(unittest.TestCase):
    def test_accept(self):
        for word in ('', '1', '11', '00', '010', '1001', '0000'):
            with self.subTest(word=word):
                self.assertTrue(even_zeros(word))

    def test_reject(self):
        for word in ('0', '10', '011', '000', '2', 'abc'):
            with self.subTest(word=word):
                self.assertFalse(even_zeros(word))


class TestGrammar(unittest.TestCase):
    def test_accept(self):
        for word in ('ab', 'aabb', 'aaabbb', 'aaaabbbb'):
            with self.subTest(word=word):
                self.assertTrue(anbn(word))

    def test_reject(self):
        for word in ('', 'a', 'b', 'aab', 'abb', 'aababb', 'abab', 'ba', 'aaabbbx'):
            with self.subTest(word=word):
                self.assertFalse(anbn(word))


class TestSAT(unittest.TestCase):
    def setUp(self):
        self.sat = ((('x', True), ('y', True)), (('x', False),))
        self.unsat = self.sat + ((('y', False),),)

    def test_assignments_count_and_order(self):
        values = list(assignments(('x', 'y')))
        self.assertEqual(len(values), 4)
        self.assertEqual(values[0], {'x': False, 'y': False})
        self.assertEqual(values[-1], {'x': True, 'y': True})

    def test_sat_has_one_solution(self):
        solutions = [a for a in assignments(('x', 'y')) if satisfies(self.sat, a)]
        self.assertEqual(solutions, [{'x': False, 'y': True}])

    def test_unsat_has_no_solution(self):
        self.assertFalse(any(satisfies(self.unsat, a) for a in assignments(('x', 'y'))))

    def test_sat_report(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            run_case('A', 'SAT', self.sat)
        self.assertIn('Result: SAT | checked 2/4', output.getvalue())

    def test_unsat_report(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            run_case('B', 'UNSAT', self.unsat)
        self.assertIn('Result: UNSAT | checked 4/4', output.getvalue())


if __name__ == '__main__':
    unittest.main()
