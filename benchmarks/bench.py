"""Print the 10 census tables of chansim-lab."""
import sys
from fractions import Fraction as F
from math import ceil, log2
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chansim.core import (  # noqa: E402
    average_input_self_fidelity, binary_top_mass, bloch_max_output_tv,
    depolarizing, empirical_exponent, holder_exponent_bound, optimal_q,
    pauli_grid, renyi_entropy, shannon_entropy, single_shot_census,
    tv_distance, uniform_fidelity, worst_input_self_fidelity, best_fidelity,
)


def table1():
    print("== 1. Single-shot Pauli census, denominator 10 (286 channels) ==")
    for m, r in single_shot_census().items():
        print(f"M={m}: mean F*={r['mean']}={float(r['mean']):.4f} "
              f"min={r['min']} perfect={r['perfect']}/{r['count']}")


def table2():
    print("== 2. n-copy dephasing: exact top-2^k mass, rate k/n vs H(e) ==")
    for e in (F(1, 10), F(1, 4), F(2, 5)):
        h = shannon_entropy((1 - e, e))
        print(f"e={e} H={h:.4f} bits")
        for n in (8, 16, 32):
            cells = []
            for k in range(0, n + 1, max(1, n // 4)):
                mass = binary_top_mass(n, e, k)
                cells.append(f"k={k} F={float(mass):.4f}")
            print(f"  n={n}: " + "  ".join(cells))


def table3():
    print("== 3. Strong-converse decay below threshold (e=1/4, H=0.8113) ==")
    e = F(1, 4)
    for rate_num, rate_den in ((1, 4), (1, 2), (3, 4)):
        rate = rate_num / rate_den
        cells = []
        for n in (8, 16, 24, 32, 48):
            k = int(rate * n)
            exp, mass = empirical_exponent(n, e, k)
            cells.append(f"n={n} F={float(mass):.2e} E={exp:.4f}")
        print(f"R={rate}: " + "  ".join(cells))


def table4():
    print("== 4. Holder/Renyi exponent bound vs empirical (e=1/4) ==")
    p = (F(3, 4), F(1, 4))
    alphas = [1 + i / 20 for i in range(1, 61)]
    for rate in (0.25, 0.5, 0.75):
        bound, a = holder_exponent_bound(p, rate, alphas)
        emp, _ = empirical_exponent(48, F(1, 4), int(rate * 48))
        print(f"R={rate}: bound E>={bound:.4f} at alpha={a:.2f} "
              f"(H_alpha={renyi_entropy(p, a):.4f}), empirical n=48 E={emp:.4f}")
    print("Renyi H_alpha e=1/4: " + "  ".join(
        f"a={a}: {renyi_entropy(p, a):.4f}" for a in (0.5, 0.75, 1, 1.5, 2, 4)))


def table5():
    print("== 5. Uniform-on-support q vs optimal q (Pauli grid denom 10) ==")
    grid = list(pauli_grid())
    for m in (1, 2, 3):
        gaps = [float(best_fidelity(p, m)) - uniform_fidelity(p, m) for p in grid]
        print(f"M={m}: mean gap={sum(gaps)/len(gaps):.4f} max gap={max(gaps):.4f} "
              f"gap=0 count={sum(1 for g in gaps if g < 1e-12)}/{len(grid)}")


def table6():
    print("== 6. TV distance of optimal q: identity TV = 1 - F* (census check) ==")
    grid = list(pauli_grid())
    for m in (1, 2, 3):
        ok = all(tv_distance(p, optimal_q(p, m)) == 1 - best_fidelity(p, m)
                 for p in grid)
        mean_tv = sum(tv_distance(p, optimal_q(p, m)) for p in grid) / len(grid)
        print(f"M={m}: identity holds on all {len(grid)}: {ok}, mean TV={mean_tv}")


def table7():
    print("== 7. Depolarizing channel vs entanglement-breaking cap F_e<=1/2 ==")
    for e in (F(1, 10), F(1, 4), F(1, 2), F(3, 4), F(9, 10)):
        p = depolarizing(e)
        cells = "  ".join(f"M={m} F*={best_fidelity(p, m)}" for m in range(1, 5))
        print(f"e={e}: {cells}")


def table8():
    print("== 8. Finite blocklength: smallest n with F>=99/100 at R=H+delta,")
    print("      and F at R=H-delta (e=1/4, k=round(R n)) ==")
    e = F(1, 4)
    h = shannon_entropy((1 - e, e))
    for delta in (0.05, 0.1, 0.2):
        found = None
        for n in range(4, 1201):
            k = int((h + delta) * n)
            if k < n and binary_top_mass(n, e, k) >= F(99, 100):
                found = n
                break
        cells = []
        for n in (16, 32, 64):
            k = int((h - delta) * n)
            cells.append(f"n={n} F={float(binary_top_mass(n, e, k)):.4f}")
        note = " (H+delta>=1: rate cap 1 bit/copy)" if h + delta >= 1 else ""
        print(f"delta={delta}: n_min(above)={found}{note}; below: " + "  ".join(cells))


def table9():
    print("== 9. Message alphabet granularity: M vs next power of two ==")
    p = (F(1, 2), F(1, 4), F(1, 8), F(1, 8))
    for m in range(1, 5):
        bits = ceil(log2(m)) if m > 1 else 0
        print(f"M={m}: F*={best_fidelity(p, m)} bits needed={bits} "
              f"waste={2**bits - m} unused messages at {bits} bits")
    grid = list(pauli_grid())
    gain = sum(best_fidelity(p, 4) - best_fidelity(p, 3) for p in grid) / len(grid)
    print(f"mean F* gain M=3->4 over grid: {gain} = {float(gain):.4f} (cost: 2nd bit)")


def table10():
    print("== 10. Worst-input vs average-input self-fidelity of Pauli q ==")
    grid = list(pauli_grid())
    gaps = [average_input_self_fidelity(q) - worst_input_self_fidelity(q)
            for q in grid]
    print(f"mean gap={sum(gaps)/len(gaps)}={float(sum(gaps)/len(gaps)):.4f} "
          f"max gap={max(gaps)} zero-gap={sum(1 for g in gaps if g == 0)}/{len(grid)}")
    for q in ((F(1), 0, 0, 0), (F(3, 4), F(1, 12), F(1, 12), F(1, 12)),
              (F(1, 2), F(1, 2), 0, 0), (F(1, 4),) * 4):
        q = tuple(F(x) for x in q)
        print(f"q={q}: worst={worst_input_self_fidelity(q)} "
              f"avg={average_input_self_fidelity(q)}")
    p = (F(1, 2), F(1, 4), F(1, 8), F(1, 8))
    q = optimal_q(p, 2)
    print(f"Bloch-grid max output TV p vs optimal M=2 q: "
          f"{bloch_max_output_tv(p, q):.4f}; TV(p,q)={tv_distance(p, q)}="
          f"{float(tv_distance(p, q)):.4f}; 1-F*={1 - best_fidelity(p, 2)}")


if __name__ == "__main__":
    for fn in (table1, table2, table3, table4, table5,
               table6, table7, table8, table9, table10):
        fn()
