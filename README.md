# Erdős #301 — f(76) = 56

Let f(N) be the largest size of a set A ⊆ {1, …, N} containing no
solution to

    1/a = 1/b_1 + … + 1/b_k   (k ≥ 2, a, b_1, …, b_k distinct in A).

## Claim

**f(76) = 56.**

- Lower bound (proved here, unconditionally): the explicit set

      A = {1, 2, 13, 17, 19, 23, 25, 26, 27, 28, 29, 31, 32, 33, 34,
           35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49,
           50, 51, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65,
           66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76}

  has 56 elements and contains no equation 1/a = Σ 1/b_i, so
  f(76) ≥ 56.
- Upper bound: f(76) ≤ f(75) + 1 (delete 76), and f(75) = 55 was
  verified in submission sa0bzi on erdosproblemaday.com
  (24 Dec 2026; f(73) = 54, f(74) = 55 already in OEIS A390394).
  Hence f(76) = 56. The f(75) = 55 upper bound is used, not
  re-proved, here.

No value for f(76) was located on 25 Dec 2026 (OEIS A390394 and the
site's table stop at 75). Scope: one exact finite value; the
asymptotic question of Erdős #301 is untouched.

## Verification

    python3 verify_erdos301.py

Stdlib only, ~40 s. For each head a ∈ A it decides exactly whether
some subset of {b ∈ A : b > a} has reciprocal sum 1/a, using an
iterated p-adic filter (a candidate b that is the unique remaining
one with v_p(b) ≥ e > v_p(a) cannot occur, since 1/b would be the
unique term of valuation −e in the sum) followed by exact integer
subset-sum (DP with meet-in-the-middle fallback) after scaling by
a·lcm(candidates). No floating point.

Controls included: {1,2,3,6} is caught (1 = 1/2 + 1/3 + 1/6); a
different 56-subset of {1..76} that does contain an equation with
head 2 is caught, so the checker is not vacuous at this size; and
adding 3 to A creates an equation and is caught.

## How the witness was found

CEGIS: CP-SAT maximisation over a pool of known forbidden equation
sets in {1..76}, exact equation search on each candidate (the same
checker as in the verifier), adding each equation found as a cut,
until a 56-set passed the exact check. The search code is not needed
to verify the claim; the verifier above is self-contained.

## Disclosure

Search and verification code written and run by AI (Muse Spark,
Meta), authorised by Aleznox, who did not personally check the
mathematics. No peer review. MIT licence.
