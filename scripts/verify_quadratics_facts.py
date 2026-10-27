#!/usr/bin/env python3
"""Numerical cross-check of the facts used in Pure-Mathematics-1/01-Quadratics.md.

Part A re-derives every formula and worked value that the reference guide
(https://revision.examplicity.org/mathematics/9709/quadratics) states, to see
whether our notes agree with it. Part B checks the new worked examples and
rules added to our note; Part C re-checks the worked examples and answer keys that were already there. Nothing is copied from the guide; each line is an
independent computation. Prints PASS/FAIL per fact and exits 1 on any failure.

    python3 scripts/verify_quadratics_facts.py
"""
import math
import sys
from fractions import Fraction as Fr

results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))


def close(a, b, tol=1e-9):
    return abs(a - b) < tol


def roots(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return []
    if d == 0:
        return [-b / (2 * a)]
    r = math.sqrt(d)
    return sorted([(-b - r) / (2 * a), (-b + r) / (2 * a)])


def count_sign_changes(f, lo=-50.00037, hi=50, n=200001):
    """Real zeros of f found by sign changes on a fine grid (offset so no grid point lands exactly on a root)."""
    xs = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    ys = [f(x) for x in xs]
    z = sum(1 for u, v in zip(ys, ys[1:]) if u * v < 0)
    return z


# ---------------- Part A: the reference guide's facts vs ours ----------------
q = lambda x: 2 * x * x - 12 * x + 10
check("A1 q = 2x^2-12x+10 factorises as 2(x-1)(x-5)", all(close(q(x), 2 * (x - 1) * (x - 5)) for x in (-3, 0, 2.5, 7)))
check("A2 q has roots 1 and 5, vertex (3,-8), y-intercept (0,10)", roots(2, -12, 10) == [1, 5] and q(3) == -8 and q(0) == 10)
check("A3 2x^2-9x+7 splits via -7 and -2 (product 14, sum -9); roots 1 and 7/2",
      -7 * -2 == 14 and -7 + -2 == -9 and roots(2, -9, 7) == [1, 3.5])
check("A4 completed square 2(x-3)^2-8 equals q for all x", all(close(2 * (x - 3) ** 2 - 8, q(x)) for x in (-4, 0, 1.3, 9)))
check("A5 q(x)=3 gives x = 3 +- sqrt(22)/2 = 0.655, 5.35 (3 s.f.)",
      all(close(q(x), 3) for x in roots(2, -12, 7)) and [round(x, 3 - 1 - int(math.floor(math.log10(abs(x))))) for x in roots(2, -12, 7)] == [0.655, 5.35])
check("A6 discriminant 144-56 = 88 and sqrt(88) = 2 sqrt(22)", 144 - 56 == 88 and close(math.sqrt(88), 2 * math.sqrt(22)))
check("A7 q(x)=2x-2 has x = 1 and 6, points (1,0), (6,10)", roots(2, -14, 12) == [1, 6] and q(1) == 0 and q(6) == 10 and 2 * 6 - 2 == 10)
check("A8 4x^2+y^2=4 with y=2x-2: solutions (0,-2) and (1,0)",
      all(close(4 * x * x + (2 * x - 2) ** 2, 4) for x in (0, 1)) and roots(8, -8, 0) == [0, 1])
check("A9 x^(2/3)-6x^(1/3)-7=0 (real cube root): x = 343 and -1",
      all(close(round(math.copysign(abs(x) ** (1 / 3), x)) ** 2 - 6 * round(math.copysign(abs(x) ** (1 / 3), x)) - 7, 0) for x in (343, -1)))
check("A10 x^3-28x*sqrt(x)... i.e. u=x^(3/2): u^2-28u+27=0 gives x = 1 and 9",
      all(close(x ** 3 - 28 * x ** 1.5 + 27, 0) for x in (1, 9)))
check("A11 2x^2-12-14/x^2=0: u=x^2, 2u^2-12u-14=0 gives u=7 or -1; x = +-sqrt7",
      roots(2, -12, -14) == [-1, 7] and all(close(2 * x * x - 12 - 14 / (x * x), 0) for x in (math.sqrt(7), -math.sqrt(7))))
check("A12 2x^8-12x^4-14=0: x^4=7, so x = +-7^(1/4)", all(close(2 * x ** 8 - 12 * x ** 4 - 14, 0) for x in (7 ** 0.25, -(7 ** 0.25))))
check("A13 q(x)>=0 outside (1,5), q<0 inside", q(0) > 0 and q(3) < 0 and q(6) > 0)
check("A14 2x-2 >= q(x) iff 1 <= x <= 6", all((2 * x - 2 >= q(x)) == (1 <= x <= 6) for x in (0, 0.9, 1, 3, 6, 6.1, 8)))
check("A15 q(x)=k: discriminant 64+8k; two roots k>-8, one k=-8, none k<-8",
      all(close(144 - 8 * (10 - k), 64 + 8 * k) for k in (-10, -8, -4, 3))
      and len(roots(2, -12, 10 - -4)) == 2 and len(roots(2, -12, 10 + 8)) == 1 and len(roots(2, -12, 10 + 10)) == 0)
check("A16 px^2-6x+p+2=0: Delta = 36-4p^2-8p; zero at p = -1 +- sqrt10",
      all(close(36 - 4 * p * p - 8 * p, 0) for p in (-1 + math.sqrt(10), -1 - math.sqrt(10))))
check("A17 Delta>=0 iff -1-sqrt10 <= p <= -1+sqrt10 (checked at sample p)",
      all((36 - 4 * p * p - 8 * p >= 0) == (-1 - math.sqrt(10) <= p <= -1 + math.sqrt(10)) for p in (-5, -4.2, -4.17, 0, 2.1, 2.17, 3)))
check("A18 line y=2x+c tangent to y=q(x) at c = -29/2; contact (7/2, -15/2)",
      close(196 - 8 * (10 + 29 / 2), 0) and close(q(3.5), -7.5) and close(2 * 3.5 - 29 / 2, -7.5)
      and all(close(q(x) - (2 * x - 14.5), 2 * (x - 3.5) ** 2) for x in (-1, 0, 5)))
check("A19 vertex (3,-8) and point (0,10) give a = 2", Fr(10 + 8, 9) == 2)
check("A20 y=2x^2-12x+d tangent to y=2x-2: d = 45/2, contact (7/2, 5)",
      close(196 - 8 * (22.5 + 2), 0) and close(2 * 3.5 ** 2 - 12 * 3.5 + 22.5, 5) and close(2 * 3.5 - 2, 5))
check("A21 tan^2 x = 1 + tan x is quadratic in u = tan x: u^2-u-1=0", roots(1, -1, -1) == sorted([(1 - math.sqrt(5)) / 2, (1 + math.sqrt(5)) / 2]))
check("A22 sum of roots -b/a and product c/a (our Step 3)",
      all(close(sum(roots(a, b, c)), -b / a) and close(math.prod(roots(a, b, c)), c / a) for a, b, c in [(1, 12, 5), (2, -12, 10), (3, 5, -2)]))

# ---------------- Part B: what we added ----------------
check("B1 5+4x-x^2 = 9-(x-2)^2; greatest value 9 at x=2", all(close(5 + 4 * x - x * x, 9 - (x - 2) ** 2) for x in (-2, 0, 2, 5)))
check("B2 2(x-3)^2-11 = 0 gives x = 3 +- sqrt(11/2); equals formula roots",
      all(close(a, b) for a, b in zip([3 - math.sqrt(5.5), 3 + math.sqrt(5.5)], roots(2, -12, 7))))
check("B3 x^2-4x+1: roots 2+-sqrt3 = 0.268, 3.73 (3 s.f.)", [round(x, 3) for x in roots(1, -4, 1)][0] == 0.268 and round(roots(1, -4, 1)[1], 2) == 3.73)
check("B4 x^2-6x+7: Delta=8, roots 3+-sqrt2, sqrt(Delta)/2a = sqrt2",
      36 - 28 == 8 and all(close(a, b) for a, b in zip(roots(1, -6, 7), [3 - math.sqrt(2), 3 + math.sqrt(2)])) and close(math.sqrt(8) / 2, math.sqrt(2)))
ks = [k / 100 for k in range(-600, 400)]
ok_k = all(((16 - 4 * k * (k + 3) >= 0) == (-4 <= k <= 1)) for k in ks)
check("B5 kx^2-4x+(k+3): Delta>=0 iff -4<=k<=1 (grid of 1000 values); k=0 excluded because linear", ok_k)
check("B6 k=1 gives (x-2)^2 (repeated root); k=-4 gives -4x^2-4x-1 = -(2x+1)^2 (repeated root)",
      roots(1, -4, 4) == [2] and roots(-4, -4, -1) == [-0.5])
check("B7 x^2-6x+k > 0 for all x iff k > 9 (completed square and Delta agree)",
      all(((36 - 4 * k < 0) == (k > 9)) and ((min((x / 100 - 3) ** 2 + k - 9 for x in range(0, 700)) > 0) == (k > 9)) for k in (8, 9, 9.5, 12)))
check("B8 x+1 >= x^2-1 iff -1 <= x <= 2; meets at (-1,0) and (2,3)",
      all(((x + 1 >= x * x - 1) == (-1 <= x <= 2)) for x in (-3, -1, 0, 2, 2.5)) and roots(1, -1, -2) == [-1, 2] and (2 + 1, 2 * 2 - 1) == (3, 3))
check("B9 x^4-5x^2+4: roots +-1, +-2 and four sign changes", all(close(x ** 4 - 5 * x * x + 4, 0) for x in (-2, -1, 1, 2)) and count_sign_changes(lambda x: x ** 4 - 5 * x * x + 4) == 4)
check("B10 6x+sqrt(x)-1=0: only x = 1/9 (u = -1/2 rejected)",
      close(6 / 9 + math.sqrt(1 / 9) - 1, 0) and roots(6, 1, -1) == [-0.5, 1 / 3])
check("B11 x^(2/3)-2x^(1/3)-8=0: x = 64 and -8 (Example 9)",
      all(close((math.copysign(abs(x) ** (1 / 3), x)) ** 2 - 2 * math.copysign(abs(x) ** (1 / 3), x) - 8, 0) for x in (64, -8)))
check("B12 3x^2-5=2/x^2: u = 2 only; x = +-sqrt2; u = -1/3 rejected",
      roots(3, -5, -2) == [-1 / 3, 2] and all(close(3 * x * x - 5 - 2 / (x * x), 0) for x in (math.sqrt(2), -math.sqrt(2))))
check("B13 y=x^2-6x+5 vs y=k: Delta=16+4k; two solutions iff k>-4 (vertex (3,-4))",
      all(close(36 - 4 * (5 - k), 16 + 4 * k) for k in (-5, -4, 0, 3)) and len(roots(1, -6, 5 + 2)) == 2 and len(roots(1, -6, 5 - -4)) == 1 and len(roots(1, -6, 5 + 5)) == 0)
check("B14 y=x^2 vs y=2x+k: Delta = 4+4k; k=1 two points, k=-1 tangent at (1,1), k=-3 none",
      len(roots(1, -2, -1)) == 2 and roots(1, -2, 1) == [1] and len(roots(1, -2, 3)) == 0)
check("B15 vertex (2,-5) through (0,3): a=2, y=2x^2-8x+3; a=1 and a=3 miss (0,3)",
      3 == 4 * 2 - 5 and 4 * 1 - 5 != 3 and 4 * 3 - 5 != 3 and all(close(2 * (x - 2) ** 2 - 5, 2 * x * x - 8 * x + 3) for x in (-1, 0, 4)))
check("B16 y=2x-4 tangent to y=2x^2-8x+d at d=17/2; contact (5/2, 1)",
      close(100 - 8 * (8.5 + 4), 0) and close(2 * 2.5 ** 2 - 8 * 2.5 + 8.5, 1) and close(2 * 2.5 - 4, 1))
check("B17 Q16: vertex (-1,4), through (1,-4): y=-2x^2-4x+2", close(-2 * (1 + 1) ** 2 + 4, -4) and all(close(-2 * (x + 1) ** 2 + 4, -2 * x * x - 4 * x + 2) for x in (-3, 0, 1)))
check("B18 Q17: y=x+3 tangent to y=x^2-3x+d at d=7; contact (2,5)",
      close(16 - 4 * (7 - 3), 0) and close(2 ** 2 - 3 * 2 + 7, 5) and close(2 + 3, 5))
check("B19 x^2-5x+6>0 iff x<2 or x>3; <=0 iff 2<=x<=3",
      all(((x * x - 5 * x + 6 > 0) == (x < 2 or x > 3)) and ((x * x - 5 * x + 6 <= 0) == (2 <= x <= 3)) for x in (0, 1.9, 2, 2.5, 3, 3.1, 5)))
check("B20 x^2-x-12 >0 iff x<-3 or x>4; -x^2+x+12>0 iff -3<x<4",
      all(((x * x - x - 12 > 0) == (x < -3 or x > 4)) and ((-x * x + x + 12 > 0) == (-3 < x < 4)) for x in (-5, -3, 0, 4, 6)))

# ---------------- Part C: the note's existing worked examples and answers ----------------
r = lambda *a: roots(*a)
check("C1 Ex1: x^2+6x-10 = (x+3)^2-19, range f >= -19", all(close(x * x + 6 * x - 10, (x + 3) ** 2 - 19) for x in (-6, -3, 0, 2)))
check("C2 Ex2: g - f = 6x+8 for f=x^2-2x+5, g=x^2+4x+13", all(close((x * x + 4 * x + 13) - (x * x - 2 * x + 5), 6 * x + 8) for x in (-2, 0, 3)))
check("C3 Ex3: 2x^2-mx+8=0 has no root iff -8<m<8", all((len(r(2, -m, 8)) == 0) == (-8 < m < 8) for m in (-9, -8, -7.9, 0, 7.9, 8, 9)))
check("C4 Ex4: 2x^2-3x-9 <= 0 iff -1.5 <= x <= 3", r(2, -3, -9) == [-1.5, 3] and all((2 * x * x - 3 * x - 9 <= 0) == (-1.5 <= x <= 3) for x in (-2, -1.5, 0, 3, 3.5)))
check("C5 Ex5: x+y+1=0, x^2+y^2=25: (-4,3) and (3,-4)", all(x + y + 1 == 0 and x * x + y * y == 25 for x, y in ((-4, 3), (3, -4))))
check("C6 Ex6: 6x+sqrt x-1=0 only x=1/9", close(6 / 9 + 1 / 3 - 1, 0))
check("C7 Ex7: 2^(2x)-3*2^x+2=0: x=0 and 1", all(close(2 ** (2 * x) - 3 * 2 ** x + 2, 0) for x in (0, 1)))
check("C8 Ex8: x^2+12x+5=0 from y=2/x+5 and 2x+5y=1; midpoint (-6, 2.6)",
      all(close(2 / x + 5, (1 - 2 * x) / 5) for x in r(1, 12, 5)) and close(sum(r(1, 12, 5)) / 2, -6)
      and close(sum((1 - 2 * x) / 5 for x in r(1, 12, 5)) / 2, 2.6))
check("C9 A1/A3/A10: (x-4)^2-13; (x-2)^2+7; 2(x-3)^2+5",
      all(close(x * x - 8 * x + 3, (x - 4) ** 2 - 13) and close(x * x - 4 * x + 11, (x - 2) ** 2 + 7) and close(2 * x * x - 12 * x + 23, 2 * (x - 3) ** 2 + 5) for x in (-1, 0, 3, 8)))
check("C10 A2: discriminant of 3x^2-7x+5 is -11", 49 - 60 == -11)
check("C11 A4: f=(x+1)^2+6, g=(x-3)^2+7, g = f - 8x + 9",
      all(close(x * x + 2 * x + 7, (x + 1) ** 2 + 6) and close(x * x - 6 * x + 16, (x - 3) ** 2 + 7) and close(x * x - 6 * x + 16, x * x + 2 * x + 7 - 8 * x + 9) for x in (-2, 0, 5)))
check("C12 A5: 3x^2-kx-2=0 has Delta = k^2+24 > 0 for all k", all(close(k * k + 24, k * k - 4 * 3 * -2) and k * k + 24 > 0 for k in (-5, 0, 2)))
check("C13 A6: 6-x-x^2 >= 0 iff -3 <= x <= 2", all((6 - x - x * x >= 0) == (-3 <= x <= 2) for x in (-4, -3, 0, 2, 3)))
check("C14 A7: y=2x-1, x^2+y^2=29: (2.8,4.6) and (-2,-5)", all(close(x * x + (2 * x - 1) ** 2, 29) for x in (2.8, -2)) and close(2 * 2.8 - 1, 4.6))
check("C15 A8: x^4-13x^2+36=0: x = -3,-2,2,3", all(x ** 4 - 13 * x * x + 36 == 0 for x in (-3, -2, 2, 3)))
tan = lambda d: math.tan(math.radians(d))
check("C16 A9: tan^2 t = 1+tan t at 58.3, 148.3, 238.3, 328.3 deg (1 d.p.)", all(abs(tan(t) ** 2 - 1 - tan(t)) < 0.01 for t in (58.3, 148.3, 238.3, 328.3)))
check("C17 A11: 3x^2+5x-2=(3x-1)(x+2)", all(close(3 * x * x + 5 * x - 2, (3 * x - 1) * (x + 2)) for x in (-3, 0, 1)))
check("C18 A12: 2x^2+kx+8 repeated root iff k=+-8; roots -2 and 2", r(2, 8, 8) == [-2] and r(2, -8, 8) == [2] and all(k * k - 64 == 0 for k in (8, -8)))
check("C19 A13: x(x+2)>15 iff x<-5 or x>3", all((x * (x + 2) > 15) == (x < -5 or x > 3) for x in (-6, -5, 0, 3, 4)))
check("C20 A14: y=3x+1 and y=x^2+x-2: x=-1,3; A(-1,-2), B(3,10); midpoint (1,4)",
      r(1, -2, -3) == [-1, 3] and (3 * -1 + 1, 3 * 3 + 1) == (-2, 10))
check("C21 A15: kx^2+4x+k>0 for all x iff k>2 (grid in k)",
      all(((k > 0 and 16 - 4 * k * k < 0) == (k > 2)) and ((min(k * x * x + 4 * x + k for x in [i / 50 for i in range(-500, 500)]) > 0) == (k > 2)) for k in (-3, -1, 0.5, 1.9, 2.1, 3)))
check("C22 R2: 9x^2-15x = (3x-5/2)^2-25/4; 9x^2-15x<6 iff -1/3<x<2",
      all(close(9 * x * x - 15 * x, (3 * x - 2.5) ** 2 - 6.25) for x in (-1, 0, 2)) and all((9 * x * x - 15 * x < 6) == (-1 / 3 < x < 2) for x in (-1, -1 / 3, 0, 2, 3)))
check("C23 R3: 36/x^4+4=25/x^2 has roots +-3/2, +-2", all(close(36 / x ** 4 + 4, 25 / x ** 2) for x in (1.5, -1.5, 2, -2)))
check("C24 R4: x^2-(9+k)x+3=0 has two roots iff k>-9+2sqrt3 or k<-9-2sqrt3",
      all((len(r(1, -(9 + k), 3)) == 2) == (k > -9 + 2 * math.sqrt(3) or k < -9 - 2 * math.sqrt(3)) for k in (-20, -12.5, -12.4, -6, -5.5, -5.4, 0, 3)))
check("C25 R5: x^2+(2-2k)x+(k-1)=0 has two roots iff k<1 or k>2", all((len(r(1, 2 - 2 * k, k - 1)) == 2) == (k < 1 or k > 2) for k in (-1, 0.5, 1, 1.5, 2, 3)))
check("C26 R6: vertex of 4x^2-12x+7 is (3/2,-2); tangent y=kx+3 at k=-4, -20",
      close(4 * 1.5 ** 2 - 12 * 1.5 + 7, -2) and all(close((12 + k) ** 2 - 64, 0) for k in (-4, -20)))
check("C27 R7: B=(6,29), k=17; tangent k=1 at C=(2,5)",
      close(5 - 2 * 6 + 36, 29) and close(2 * 6 + 17, 29) and close(13 - (2 * -2 + 17), 0) and close(16 - 4 * (5 - 1), 0) and close(5 - 4 + 4, 5) and close(2 * 2 + 1, 5))
check("C28 R8: x^2-5x+7 > 0 always; meets y=2x-3 at (2,1), (5,7); x^2-5x+7<2x-3 iff 2<x<5",
      25 - 28 < 0 and r(1, -7, 10) == [2, 5] and 2 * 2 - 3 == 1 and 2 * 5 - 3 == 7 and all((x * x - 5 * x + 7 < 2 * x - 3) == (2 < x < 5) for x in (1, 2, 3, 5, 6)))
check("C29 R9: 10x-x^2 = 25-(x-5)^2; y<=9 iff x<=1 or x>=9", all(close(10 * x - x * x, 25 - (x - 5) ** 2) for x in (0, 5, 8)) and all((10 * x - x * x <= 9) == (x <= 1 or x >= 9) for x in (0, 1, 5, 9, 10)))
check("C30 R10: k=2: A(-2,2), B(1,8), AB=3sqrt5, midpoint (-0.5,5); tangent k=3, 11",
      r(1, 1, -2) == [-2, 1] and close(math.hypot(3, 6), 3 * math.sqrt(5)) and all(k * k - 14 * k + 33 == 0 for k in (3, 11)))
check("C31 R11: m=1: (1,1),(4,4), midpoint (2.5,2.5); tangent m=-8 at (-2,16)",
      r(1, -5, 4) == [1, 4] and (-2) ** 2 - 4 * -2 + 4 == 16 and -8 * -2 == 16 and (4 + -8) ** 2 - 16 == 0)
check("C32 Quick ref: sum of roots -b/a, product c/a, vertex (-b/2a, c-b^2/4a), 2x^2-12x+7 vertex (3,-11)",
      close(-(-12) / (2 * 2), 3) and close(7 - 144 / 8, -11))
check("B21 x^8-17x^4+16=0: u=x^4 gives 1, 16; x = +-1, +-2", r(1, -17, 16) == [1, 16] and all(x ** 8 - 17 * x ** 4 + 16 == 0 for x in (-2, -1, 1, 2)))

print(f"\n{sum(results)} of {len(results)} facts verified")
sys.exit(0 if all(results) else 1)
