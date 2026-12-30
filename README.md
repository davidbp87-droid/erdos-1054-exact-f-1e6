# Erdős #1054 — exact f(n) for n ≤ 10^6 (OEIS A167485 extension)

**Partial finite result. Problem #1054 itself was already solved by others
(see below); this package does not solve it, improves no asymptotic bound,
and carries no prize. It extends the exact table of f(n) from the OEIS
b-file frontier n ≤ 20,000 to n ≤ 1,000,000.**

## Statement

For n ≥ 1 let f(n) be the least positive integer m such that n is the sum
of the k smallest positive divisors of m for some k ≥ 1 (the divisor 1 is
included), and f(n) = 0 if no such m exists. This is OEIS A167485 and the
function of Erdős Problem #1054, which asked whether f(n) = o(n), whether
that holds for almost all n, and whether limsup f(n)/n = ∞.

Those questions were answered by others in 2026: Chae, Fraiture, Hou,
Kovač, Kudeba, Shakov and Vidal, *On the first occurrence of an integer as
a prefix sum of divisors* (2026), prove f is defined exactly on
n ∉ {2, 5}, f(n) = o(n) fails strongly, and limsup f(n)/n = ∞; the
Erdős Problem a Day review of 5 December 2026 (submission 4tmjua, VERIFIED)
records this and notes their own sieve over m ≤ 2·10^7 reproduced f(n) for
n ≤ 20,000 (matching OEIS) and found every n ≤ 10^6, n ∉ {2,5},
represented. Formal Conjectures marks #1054 research solved.

## Result here

Exact values f(n) for every 0 ≤ n ≤ 1,000,000 in `data/f_1e6.txt`
(f(0) = 1 by the OEIS convention, f(2) = f(5) = 0), extending the OEIS
A167485 b-file (Robert Israel, 26 September 2024, n = 0..20,000) by the
980,000 new values n = 20,001..1,000,000, as far as we could find on
30 December 2026 (see NOVELTY.md; a negative search is not a priority
proof).

Facts read off the table (all exact, finite):

- The scan over m in increasing order first completes the range at
  m = 17,058,652, which is also max f(n) on the range, at n = 984,251.
- max f(n)/n on 6 ≤ n ≤ 10^6 is 17.7099772774… at n = 687,422
  (f = 12,174,228); the previous ratio record in the range is
  17.3095… at n = 71,129 (f = 1,231,204), itself beyond the OEIS range.
- f(10) = 12, f(100) = 124, f(1000) = 1324, f(10^4) = 8743,
  f(10^5) = 71193, f(10^6) = 640737.
- #{6 ≤ n ≤ 10^6 : f(n)/n > t} = 693692, 318931, 22357, 304, 10 for
  t = 1, 2, 5, 10, 15.
- First new values: f(20001..20010) = 48168, 23150, 43950, 14616, 26790,
  11428, 12870, 106544, 44991, 21156.

## Method and verification

`compute.c` scans m = 1, 2, … in order (smallest-prime-factor sieve,
divisors generated from the factorisation, sorted, prefix sums recorded
the first time each n is seen). First sighting in an increasing scan is
exactly minimality; the scan stops only when every n ≤ 10^6, n ∉ {2,5},
has been seen, so every table entry is exact, not an upper bound.

Adversarial checks, all in `run_tests.sh`:

1. `verify2.c` — a second, independent implementation (segmented sieve
   blocks; each m factored by trial division with primes; divisors built
   by recursion over prime powers) rebuilds f from scratch and compares
   all 1,000,001 entries.
2. `verify.py` — witness check: for every n, f(n) is factored by trial
   division and some prefix of its sorted divisors is checked to sum to
   n; the table is checked against OEIS A167485 sample values; mutated
   tables (four single-entry changes) are rejected as negative controls.
3. Clean-copy regeneration: `compute` rerun from a fresh copy reproduces
   `data/f_1e6.txt` byte-for-byte; `SHA256SUMS` covers the package.

## Reproduce

    ./run_tests.sh        # builds, regenerates, verifies (a few minutes)

or individually:

    gcc -O2 -o compute compute.c
    nice -n 10 ./compute 1000000 20000000 data/f_1e6.txt
    gcc -O2 -o verify2 verify2.c
    nice -n 10 ./verify2 data/f_1e6.txt 1000000 20000000
    python3 verify.py data/f_1e6.txt

## Authorship and disclosure

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
The mathematics, code and text were produced by Muse (Meta) Spark 1.3
under David Balsa's direction; David authorised the work and did not
personally check the computation. No human peer review is claimed.
