"""Exact census toy model of entanglement-assisted quantum channel simulation.

Inspired by arXiv:2612.39065 (abstract only).  Toy formalisation: the target
is a Pauli channel with distribution p over the 4 Paulis; a simulation using
M classical messages is a Pauli channel q whose support has size <= M
(mixtures of M Pauli unitaries).  Entanglement fidelity between the Choi
states (diagonal in the Bell basis) is F(p, q) = (sum_i sqrt(p_i q_i))^2.
All census quantities are exact Fractions unless a logarithm is involved.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, log2, sqrt

F = Fraction


def compositions(total, parts):
    """All tuples of `parts` nonnegative ints summing to `total`."""
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def pauli_grid(denom=10):
    """All Pauli distributions with denominator `denom`."""
    for c in compositions(denom, 4):
        yield tuple(F(x, denom) for x in c)


def best_fidelity(p, m):
    """Optimal entanglement fidelity with support <= m: sum of m largest p_i.

    Optimal q is p renormalised on the top-m support (Cauchy-Schwarz).
    """
    return sum(sorted(p, reverse=True)[:m], F(0))


def optimal_q(p, m):
    order = sorted(range(len(p)), key=lambda i: -p[i])
    support = order[:m]
    total = sum(p[i] for i in support)
    q = [F(0)] * len(p)
    if total:
        for i in support:
            q[i] = p[i] / total
    return tuple(q)


def tv_distance(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) / 2


def uniform_fidelity(p, m):
    """Fidelity when q is uniform on the top-m support (float: square roots)."""
    top = sorted(p, reverse=True)[:m]
    return (sum(sqrt(float(x)) for x in top) ** 2) / m


def single_shot_census(denom=10):
    """Distribution of best_fidelity(p, m) over the Pauli grid, m = 1..4."""
    rows = {}
    grid = list(pauli_grid(denom))
    for m in range(1, 5):
        vals = [best_fidelity(p, m) for p in grid]
        rows[m] = {
            "count": len(grid),
            "mean": sum(vals) / len(vals),
            "min": min(vals),
            "perfect": sum(1 for v in vals if v == 1),
        }
    return rows


def binary_top_mass(n, e, k):
    """Exact top-2^k mass of n i.i.d. Bernoulli(e) sequences (e <= 1/2).

    Sequences are sorted by weight (number of errors); ties at the boundary
    weight are taken partially, which is exact for the top-M mass.
    """
    budget = 1 << k
    mass = F(0)
    for w in range(n + 1):
        count = comb(n, w)
        prob_each = e ** w * (1 - e) ** (n - w)
        if budget >= count:
            mass += count * prob_each
            budget -= count
            if budget == 0:
                break
        else:
            mass += budget * prob_each
            budget = 0
            break
    return mass


def shannon_entropy(p):
    return -sum(float(x) * log2(float(x)) for x in p if x)


def renyi_entropy(p, alpha):
    if alpha == 1:
        return shannon_entropy(p)
    s = sum(float(x) ** alpha for x in p if x)
    return log2(s) / (1 - alpha)


def holder_exponent_bound(p, rate, alphas):
    """Classical Holder bound: E >= sup_{a>1} ((a-1)/a) (H_a(p) - rate)."""
    best = (0.0, None)
    for a in alphas:
        val = ((a - 1) / a) * (renyi_entropy(p, a) - rate)
        if val > best[0]:
            best = (val, a)
    return best


def empirical_exponent(n, e, k):
    mass = binary_top_mass(n, e, k)
    return -log2(float(mass)) / n, mass


def depolarizing(e):
    return (1 - e, e / 3, e / 3, e / 3)


def worst_input_self_fidelity(q):
    """min over pure inputs of <psi| N_q(|psi><psi|) |psi> for Pauli q.

    Equals q0 + min(q1, q2, q3): the worst input is an eigenstate of the
    least likely non-identity Pauli.  Average over the Bloch sphere is
    q0 + (q1+q2+q3)/3.
    """
    return q[0] + min(q[1:])


def average_input_self_fidelity(q):
    return q[0] + sum(q[1:]) / 3


def bloch_max_output_tv(p, q, steps=24):
    """Max over a Bloch-sphere grid of output trace distance (float check)."""
    d = [float(a - b) for a, b in zip(p, q)]
    best = 0.0
    for i in range(steps + 1):
        x = -1 + 2 * i / steps
        for j in range(steps + 1):
            y = -1 + 2 * j / steps
            r2 = x * x + y * y
            if r2 > 1:
                continue
            z = sqrt(1 - r2)
            for zz in (z, -z):
                # output Bloch vector difference components
                dx = (d[0] + d[1] - d[2] - d[3]) * x
                dy = (d[0] - d[1] + d[2] - d[3]) * y
                dz = (d[0] - d[1] - d[2] + d[3]) * zz
                tv = 0.5 * sqrt(dx * dx + dy * dy + dz * dz)
                best = max(best, tv)
    return best
