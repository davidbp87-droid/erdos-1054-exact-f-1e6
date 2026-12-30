# Novelty check — Erdős #1054 exact f(n) table to 10^6

Checked 30 December 2026, before computing and refreshed before publishing.
A negative search is not a proof of priority.

## What was already known

- OEIS A167485 b-file (Robert Israel, Maple, 26 September 2024): exact
  f(n) for n = 0..20,000. The b-file itself was read (40,004 lines
  including blanks). Gap: the OEIS sequence page's Links section was not
  inspected directly; only the b-file and search results about it.
- Chae–Fraiture–Hou–Kovač–Kudeba–Shakov–Vidal (2026), *On the first
  occurrence of an integer as a prefix sum of divisors*: solves #1054
  (f defined iff n ∉ {2,5}; f(n) ≠ o(n); limsup f(n)/n = ∞). It cites
  OEIS A167485 for computed values; no exact table beyond n = 20,000 was
  located in it.
- Erdős Problem a Day, submission 4tmjua (VERIFIED, reviewed
  5 December 2026): the reviewers' own sieve over m ≤ 2·10^7 reproduced
  f(n) for n ≤ 20,000 and found every n ≤ 10^6, n ∉ {2,5}, represented.
  Representability to 10^6 is therefore not new; the exact minimal
  values beyond 20,000 were not published there.
- Formal Conjectures (teorth) marks #1054 research solved; Lean
  developments by Xu (Palomar, October 2026) and Chae et al. No exact
  f(n) table to 10^6 located in them (repository trees of
  hs-chae/erdos1054_hyunsik and jif-perso/erdos_1054 inspected: Lean
  sources / a verifier, no value table).
- Zenodo/DataCite web searches for "Erdos 1054", "prefix sum of
  divisors", "A167485" (30 December 2026): no exact-value table located.
  Gap: searches were web-index based, not exhaustive API queries.
- GitHub repository search "erdos 1054" / "A167485": only the Lean
  formalisation repositories above; no table. Code search is not
  exhaustive (gap).
- Own repositories: 562 repos under davidbp87-droid checked; no prior
  erdos-1054 package (no duplication).
- EPAD December 2026: the only #1054 submission located is 4tmjua above.
  The erdosproblems.com forum thread was not read in full (gap).

## Claim, precisely

Exact f(n) for 20,001 ≤ n ≤ 1,000,000 (980,000 values) are, as far as
the searches above found, not previously published. Values n ≤ 20,000
reproduce OEIS A167485 and are not claimed as new. Representability of
n ≤ 10^6 and all asymptotic statements are due to others and are not
claimed. If an earlier table to 10^6 exists in a source not located
above, this package is an independent recomputation with certificates.
