import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chansim.core import (  # noqa: E402
    average_input_self_fidelity, best_fidelity, binary_top_mass,
    bloch_max_output_tv, depolarizing, empirical_exponent,
    holder_exponent_bound, optimal_q, pauli_grid, renyi_entropy,
    shannon_entropy, single_shot_census, tv_distance, uniform_fidelity,
    worst_input_self_fidelity,
)


class TestSingleShot(unittest.TestCase):
    def test_grid_size(self):
        self.assertEqual(len(list(pauli_grid())), 286)

    def test_census_means(self):
        rows = single_shot_census()
        self.assertEqual(rows[1]["mean"], F(408, 715))
        self.assertEqual(rows[2]["mean"], F(603, 715))
        self.assertEqual(rows[3]["mean"], F(1383, 1430))
        self.assertEqual(rows[4]["mean"], F(1))
        self.assertEqual(rows[1]["min"], F(3, 10))
        self.assertEqual(rows[2]["perfect"], 58)
        self.assertEqual(rows[3]["perfect"], 202)

    def test_best_fidelity_top_m(self):
        p = (F(1, 2), F(1, 4), F(1, 8), F(1, 8))
        self.assertEqual([best_fidelity(p, m) for m in range(1, 5)],
                         [F(1, 2), F(3, 4), F(7, 8), F(1)])

    def test_tv_identity_all_grid(self):
        for p in pauli_grid():
            for m in (1, 2, 3):
                self.assertEqual(tv_distance(p, optimal_q(p, m)),
                                 1 - best_fidelity(p, m))

    def test_uniform_gap(self):
        # p deterministic: uniform q on 2 messages halves fidelity.
        self.assertAlmostEqual(uniform_fidelity((F(1), 0, 0, 0), 2), 0.5)
        grid = list(pauli_grid())
        gaps = [float(best_fidelity(p, 3)) - uniform_fidelity(p, 3) for p in grid]
        self.assertAlmostEqual(max(gaps), 2 / 3, places=9)
        self.assertEqual(sum(1 for g in gaps if g < 1e-12), 4)


class TestBlocklength(unittest.TestCase):
    def test_binary_top_mass_endpoints(self):
        self.assertEqual(binary_top_mass(8, F(1, 4), 8), F(1))
        self.assertEqual(binary_top_mass(8, F(1, 4), 0), F(3, 4) ** 8)

    def test_binary_top_mass_monotone(self):
        vals = [binary_top_mass(16, F(1, 4), k) for k in range(17)]
        self.assertTrue(all(a <= b for a, b in zip(vals, vals[1:])))

    def test_strong_converse_decay(self):
        # R=1/2 < H(1/4)=0.8113: fidelity decays exponentially in n.
        f16 = binary_top_mass(16, F(1, 4), 8)
        f32 = binary_top_mass(32, F(1, 4), 16)
        f48 = binary_top_mass(48, F(1, 4), 24)
        self.assertTrue(f16 > f32 > f48)
        self.assertAlmostEqual(float(f48), 0.0284, places=3)

    def test_empirical_exponent_above_holder_bound(self):
        p = (F(3, 4), F(1, 4))
        alphas = [1 + i / 20 for i in range(1, 61)]
        for rate in (0.25, 0.5, 0.75):
            bound, _ = holder_exponent_bound(p, rate, alphas)
            emp, _ = empirical_exponent(48, F(1, 4), int(rate * 48))
            self.assertGreater(emp, bound)
            self.assertGreater(bound, 0)

    def test_renyi_ordering(self):
        p = (F(3, 4), F(1, 4))
        hs = [renyi_entropy(p, a) for a in (0.5, 0.75, 1, 1.5, 2, 4)]
        self.assertTrue(all(a > b for a, b in zip(hs, hs[1:])))
        self.assertAlmostEqual(shannon_entropy(p), 0.8113, places=3)


class TestDepolarizingAndInputs(unittest.TestCase):
    def test_depolarizing(self):
        p = depolarizing(F(3, 4))
        self.assertEqual([best_fidelity(p, m) for m in range(1, 5)],
                         [F(1, 4), F(1, 2), F(3, 4), F(1)])
        p = depolarizing(F(9, 10))
        self.assertEqual(best_fidelity(p, 1), F(3, 10))

    def test_worst_vs_average(self):
        q = (F(1, 2), F(1, 2), F(0), F(0))
        self.assertEqual(worst_input_self_fidelity(q), F(1, 2))
        self.assertEqual(average_input_self_fidelity(q), F(2, 3))
        q = (F(3, 4), F(1, 12), F(1, 12), F(1, 12))
        self.assertEqual(worst_input_self_fidelity(q),
                         average_input_self_fidelity(q))

    def test_bloch_tv_matches_distribution_tv(self):
        p = (F(1, 2), F(1, 4), F(1, 8), F(1, 8))
        q = optimal_q(p, 2)
        self.assertAlmostEqual(bloch_max_output_tv(p, q),
                               float(tv_distance(p, q)), places=3)


if __name__ == "__main__":
    unittest.main()
