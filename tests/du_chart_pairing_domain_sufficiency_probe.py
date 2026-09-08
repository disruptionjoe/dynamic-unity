#!/usr/bin/env python3
"""Exact controls for the chart/pairing/domain handoff boundary.

Passing establishes finite rational linear-algebra identities and the power-law
domain threshold only. It establishes no physical selector, GU claim, Born rule,
record ontology, prediction, novelty, or paper readiness.
"""

from fractions import Fraction as Q


def matmul(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0)) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def transpose(a):
    return [list(row) for row in zip(*a)]


def quadratic(a, x):
    return sum((x[i] * a[i][j] * x[j] for i in range(len(x)) for j in range(len(x))), Q(0))


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def char2(a):
    """Return constant, linear, quadratic coefficients of det(A-zI)."""
    return det2(a), -(a[0][0] + a[1][1]), Q(1)


def pencil_char2(r, m):
    """Return coefficients of det(R-zM)."""
    c0 = det2(r)
    c1 = -(r[0][0] * m[1][1] + m[0][0] * r[1][1]) + r[0][1] * m[1][0] + m[0][1] * r[1][0]
    c2 = det2(m)
    return c0, c1, c2


def main():
    # A bounded invertible but nonunitary chart.
    u = [[Q(1), Q(1)], [Q(0), Q(1)]]
    u_inv = [[Q(1), Q(-1)], [Q(0), Q(1)]]
    h = [[Q(1), Q(0)], [Q(0), Q(3)]]
    r = matmul(transpose(u_inv), matmul(h, u_inv))
    m = matmul(transpose(u_inv), u_inv)

    checks = []
    checks.append(("pulled response", r == [[Q(1), Q(-1)], [Q(-1), Q(4)]]))
    checks.append(("chart Gram", m == [[Q(1), Q(-1)], [Q(-1), Q(2)]]))
    checks.append(("generalized spectrum preserved", pencil_char2(r, m) == (Q(3), Q(-4), Q(1))))
    checks.append(("ordinary spectrum not preserved", char2(r) == (Q(3), Q(-5), Q(1)) and char2(r) != char2(h)))

    x = [Q(2), Q(-1)]
    y = [u[0][0] * x[0] + u[0][1] * x[1], u[1][0] * x[0] + u[1][1] * x[1]]
    checks.append(("response quadratic form covariant", quadratic(r, y) == quadratic(h, x)))
    checks.append(("ruler quadratic form covariant", quadratic(m, y) == sum((v * v for v in x), Q(0))))
    checks.append(("Rayleigh response requires matched ruler", quadratic(r, y) * sum((v * v for v in x), Q(0)) == quadratic(h, x) * quadratic(m, y)))

    # For h(p)~|p|^-1, ||omega^s h||^2 has tail |p|^(2s-2),
    # integrable precisely when 2s-2 < -1, i.e. s < 1/2.
    scales = [(Q(0), True), (Q(1, 4), True), (Q(1, 2), False), (Q(1), False)]
    checks.extend((f"fractional domain s={s}", ((2 * s - 2) < -1) == expected) for s, expected in scales)
    checks.append(("free form endpoint excluded", not ((2 * Q(1, 2) - 2) < -1)))
    checks.append(("free graph endpoint excluded", not ((2 * Q(1) - 2) < -1)))

    failed = [name for name, ok in checks if not ok]
    if failed:
        raise AssertionError(f"failed checks: {failed}")
    print(f"CHART-PAIRING-DOMAIN EXACT CONTROL: {len(checks)}/{len(checks)} pass")
    print("ordinary det(R-zI)=z^2-5z+3; matched det(R-zM)=z^2-4z+3")
    print("fractional boundary threshold: s<1/2")


if __name__ == "__main__":
    main()
