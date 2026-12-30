#!/usr/bin/env python3
"""Witness check + negative controls for data/f_1e6.txt.
For every n<=10^6, n not in {2,5}: factor f(n) by trial division, list its
divisors in increasing order, and check some prefix sums to n.
Minimality is NOT checked here; it follows from the increasing-m scan in
compute.c and is recomputed independently by verify2.c.
Also checks the first values against OEIS A167485 (b-file, n=0..20000,
computed by Robert Israel, 2024-09-26; sample below) and that mutated
tables are rejected."""
import sys
from math import isqrt

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1); sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]: sieve[i*i:n+1:i] = b"\x00" * ((n - i*i)//i + 1)
    return [i for i in range(n + 1) if sieve[i]]

PRIMES = primes_upto(100000)
def prefix_sums(m):
    x, fac = m, []
    for p in PRIMES:
        if p * p > x: break
        if x % p == 0:
            e = 0
            while x % p == 0: x //= p; e += 1
            fac.append((p, e))
    if x > 1: fac.append((x, 1))
    divs = [1]
    for p, e in fac:
        cur, mul = len(divs), 1
        for _ in range(e):
            mul *= p
            divs += [d * mul for d in divs[:cur]]
    divs.sort()
    s, out = 0, []
    for d in divs: s += d; out.append(s)
    return out

OEIS_SAMPLE = {0:1,1:1,2:0,3:2,4:3,5:0,6:5,7:4,8:7,9:15,10:12,11:21,12:6,
 13:9,14:13,15:8,16:12,17:30,18:10,19:42,20:19,29:102,53:220,59:265,
 100:124,163:785,199:965,323:1585,631:3714,744:240}

def check(tab):
    for n, v in OEIS_SAMPLE.items():
        assert tab[n] == v, f"OEIS sample mismatch n={n}"
    assert tab[2] == 0 and tab[5] == 0
    cache = {}
    for n in range(1, len(tab)):
        if n in (2, 5): continue
        m = tab[n]
        assert m >= 1, f"missing f({n})"
        if m not in cache: cache[m] = set(prefix_sums(m))
        assert n in cache[m], f"witness fails n={n} m={m}"
    return True

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/f_1e6.txt"
    tab = []
    with open(path) as fh:
        for line in fh:
            n, v = line.split(); assert int(n) == len(tab); tab.append(int(v))
    assert len(tab) == 1000001, len(tab)
    check(tab); print("witness check PASS for all n<=10^6 (n!=2,5)")
    # negative controls: mutations must be rejected
    for n, delta in [(100, 1), (687422, -1), (984251, 2), (53, -1)]:
        bad = tab[:]; bad[n] += delta
        try:
            check(bad); print(f"CONTROL FAILED: mutation at {n} accepted"); return 1
        except AssertionError:
            print(f"negative control OK: mutation at n={n} rejected")
    print("ALL CHECKS PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
