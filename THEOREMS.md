# 📐 THEOREMS — Proved Lemmas of the Project (v4.1)

This file collects the statements of the project that are **actually proved**, with full
self-contained proofs. Everything else in the repository should be read as *empirical model*
or *visualization* (see [CORRECTIONS_v4.1.md](CORRECTIONS_v4.1.md) for what was retracted).
Notation: ν₂(x) is the 2-adic valuation (the largest e with 2^e | x); the *compressed*
(odd-to-odd) map is T(x) = (3x+1)/2^ν for odd x; a *blue loop* is one pass 0b → 1 → (0a or 0b).

---

## Theorem 1 (Mod-3 exclusion)

**Statement.** For any starting value, every element of the trajectory after the first
`3n+1` step satisfies x ≢ 0 (mod 3). Multiples of 3 are terminal leaves of the reverse tree.

**Proof.** 3n+1 ≡ 1 (mod 3) for every n. If x ≢ 0 (mod 3), then (3x+1)/2^ν ≡ 2^{−ν} (mod 3),
and 2 ≡ −1 (mod 3) is invertible, so 2^{−ν} ∈ {1, 2}: never 0. By induction, after the first
step all values avoid 0 mod 3, forever. ∎

---

## Theorem 2 (Blue-trap depth congruence)

**Statement.** A semi-even number n ≡ 2 (mod 4) performs **exactly d** consecutive blue loops
(0b → 1 → 0b → … → 1 → 0a) if and only if

$$n \equiv 2^{d+1} - 2 \pmod{2^{d+2}},$$

i.e. ν₂(n+2) = d+1. Among all 0b numbers, depth d occurs with relative frequency exactly 1/2^d
(measured: 50.00% / 25.00% / 12.50% / 6.25%…; zero violations up to 4·10⁵).

**Proof.** Track the auxiliary quantity N = v + 2 alongside the even values v of the
trajectory. One blue loop takes a 0b value v to the next even value w = 3(v/2) + 1, and

$$w + 2 = \tfrac{3v}{2} + 3 = \tfrac{3(v+2)}{2},$$

so each blue loop maps N ↦ 3N/2, decreasing ν₂(N) by exactly 1. The value v is semi-even (0b)
iff v ≡ 2 (mod 4) iff N ≡ 0 (mod 4) iff ν₂(N) ≥ 2. Starting from D = ν₂(n+2) ≥ 2, the
valuations along the loop chain are D, D−1, D−2, …: the value is 0b as long as its valuation is
≥ 2 — that is, for the first D−1 values — while the value with valuation 1 satisfies
v + 2 ≡ 2 (mod 4), i.e. v ≡ 0 (mod 4): it lies on 0a. Since each 0b value initiates exactly one
blue loop, their count is

$$d = D - 1 = \nu_2(n+2) - 1 \iff \nu_2(n+2) = d+1 \iff n \equiv 2^{d+1}-2 \pmod{2^{d+2}}.\;\blacksquare$$

Checks: n = 2 (ν₂(4) = 2) → d = 1 ✓; n = 6 (ν₂(8) = 3) → d = 2 ✓ (6 → 3 → 10 → 5 → 16);
n = 14 (ν₂(16) = 4) → d = 3 ✓.

**Frequency.** The condition ν₂(n+2) = d+1 singles out the residue class
2^{d+1} − 2 (mod 2^{d+2}), of density 1/2^{d+2} in ℕ; relative to the 0b class (density 1/4)
this is (1/2^{d+2}) / (1/4) = **1/2^d**. Measured: 50.00% / 25.00% / 12.50% / 6.25%…, zero
violations of the congruence up to 4·10⁵.

**Corollary.** The depth d of any 0b number is finite (ν₂(n+2) is finite); an "infinite blue
loop" is impossible. This part of the original Nautilus story is correct.

---

## Theorem 3 (Local maxima lie in 2 mod 3)

**Statement.** Under the compressed map T(x) = (3x+1)/2^ν on odd x, an ascent T(x) > x occurs
**iff ν = 1**, and then T(x) ≡ 2 (mod 3). Hence every local maximum of the odd subsequence of
any trajectory lies in the residue class 2 (mod 3) (measured: 0 violations in 50 000 ascents).

**Proof.** For ν ≥ 2: T(x) ≤ (3x+1)/4 < x for all x > 1 (since 3x+1 < 4x ⟺ x > 1). So ascent
forces ν = 1. For ν = 1: T(x) = (3x+1)/2 ≡ 2^{−1}·(3x+1) ≡ 2·1 = 2 (mod 3), because
3x+1 ≡ 1 (mod 3) and 2·2 ≡ 1 (mod 3). ∎

---

## Theorem 4 (Ascent corridors and the 2↔3 exchange)

**Statement.** Let x be odd with x ≡ 2 (mod 3), and let L be the number of consecutive ascent
steps (ν = 1) starting from x. Then

$$x \equiv 3\cdot 2^{L+1} - 1 \pmod{3 \cdot 2^{L+2}},$$

and conversely every member of that class has exactly L ascent steps. The class densities in ℕ
are 1/(3·2^{L+2}), summing to 1/6 — the exact measure of 6k+5; so finite ascent streaks exhaust
the whole class 2 (mod 3) and unbounded monotone growth has density zero. Moreover the ascent
exchanges 2 and 3: from entry x₀ = 3·2^{L+1} − 1 the peak before collapse is exactly
2·3^{L+1} − 1.

**Proof.** An ascent step requires x ≡ 3 (mod 4) (ν = 1 by Theorem 3's first part). For such x,
with N = x+1:

$$x \mapsto \frac{3x+1}{2}, \qquad N \mapsto \frac{3x+3}{2} = \frac{3N}{2}.$$

The ascent from the *next* value again requires ν = 1 there, i.e. the new N is divisible by 4,
i.e. the old N is divisible by 8. In general the ascent chain continues while ν₂(current N) ≥ 2,
and each ascent lowers ν₂(N) by exactly 1. Therefore

$$L = \nu_2(x+1) - 1 \qquad \text{for every odd } x \equiv 3 \pmod 4$$

(and L = 0 for x ≡ 1 mod 4). Now restrict to x ≡ 2 (mod 3), i.e. 3 | (x+1), and write
x+1 = 3·2^s·u with u odd. Then s = L+1 and x = 3·2^{L+1}·u − 1 with u = 2m+1, so

$$x = 3\cdot 2^{L+2}\,m + \left(3\cdot 2^{L+1} - 1\right),$$

which is the corridor formula (verified on all odd x ≡ 2 mod 3, x ≤ 4·10⁵: zero exceptions).
Conversely every member of that class has ν₂(x+1) = L+1, hence exactly L ascent steps.
The densities 1/(3·2^{L+2}) sum to 1/6 — the exact density of 6k+5 — so finite ascent streaks
exhaust the whole class 2 (mod 3). For the minimal representative x₀ = 3·2^{L+1} − 1 one has
x₀ + 1 = 3·2^{L+1}, and after L ascents N_L = (3/2)^L·N₀ = 2·3^{L+1}, so the last value before
the collapse is x_peak = 2·3^{L+1} − 1 (in general x₀ + 1 ↦ 3^{L+1}·(x₀+1)/2^L): the bases 2 and 3
are exchanged. ∎

**Remark (the other half — complete classification, v4.1).** The corridor formula covers the
class 6k+5 only. The odd numbers x ≡ 1 (mod 3) form a second, mirror family: with L as above,

$$x \equiv 2^{L+1}\,u_0 - 1 \pmod{3\cdot 2^{L+2}}, \qquad u_0 = 1 \text{ if } L \text{ is even},\; u_0 = 5 \text{ if } L \text{ is odd},$$

e.g. 1 (mod 12) for L = 0, 19 (mod 24) for L = 1, 7 (mod 48) for L = 2, 79 (mod 96) for L = 3.
Verified on all odd 3 ∤ x ≤ 4·10⁵ (133,333 numbers): zero violations in either family. The two
families together have density 1/3 — all odd numbers not divisible by 3 — so here too finite
ascent streaks exhaust the class.

---

## Theorem 5 (Depth-1 "Lyapunov" inequality)

**Statement.** For every depth-1 semi-even number n = 8m+2, the exit of its blue loop onto the
super-even framework equals 3m+1, and 3m+1 < 8m+2 for all m ≥ 1.

**Proof.** n = 8m+2 → n/2 = 4m+1 (odd) → 3(4m+1)+1 = 12m+4 = 4(3m+1) ≡ 0 (mod 4): the loop ends
on 0a (depth 1 because n ≡ 2 mod 8, Theorem 2), and the framework division yields 3m+1. Since
8m+2 − (3m+1) = 5m+1 > 0, the inequality is strict. ∎

**Honest caveat (v4.1).** For depth d ≥ 2 the analogous inequality is **false**: e.g.
62 → 31 → 94 → 47 → … → 121 with 121 > 62 (all failures lie in classes 30, 62 mod 64; about
9.67% of 0b numbers below 10⁵). So log₂n is *not* a per-step Lyapunov function for the full
system; only the average drift log₂3 − 2 ≈ −0.415 bits per compressed cycle is established.

---

## Theorem 6 (Mersenne ascent limit)

**Statement.** For x = 2^m − 1 the first m−1 compressed steps have ν = 1 exactly, with
x_t = 3^t·2^{m−t} − 1; the m-th step has ν ≥ 2 and collapses into the super-even regime. The
last value before the break is 2·3^{m−1} − 1.

**Proof.** Induction: for t < m, x_t = 3^t·2^{m−t} − 1 is odd, and
3x_t + 1 = 3^{t+1}·2^{m−t} − 2 = 2·(3^{t+1}·2^{m−t−1} − 1) where the parenthesized factor is
odd (m−t−1 ≥ 1), so ν = 1 and x_{t+1} = 3^{t+1}·2^{m−t−1} − 1. At t = m−1:
x_{m−1} = 2·3^{m−1} − 1 and 3x+1 = 2·(3^m − 1) with 3^m − 1 even, so ν ≥ 2. Verified against
the table for m = 5, 10, 20, 50, 100 (peaks 7/15/31/78/157 layers). ∎

**Corollary ("bit fuel").** Sustaining an L-step ascent requires a suitable tail of consecutive
ones; a block of L+1 trailing ones sustains exactly L ascent cycles. Fuel is finite for every
finite number — but this bounds *ascents*, it does not by itself exclude cycles or divergence.

---

## Theorem 7 (Interception rate ≈ 50%)

**Statement.** For odd x, the growth step 3x+1 lands directly on the super-even framework 0a
(i.e. ν₂(3x+1) ≥ 2) **iff x ≡ 1 (mod 4)**. Asymptotically, exactly half of all growth steps are
instantly intercepted (measured: 49.3–50.0% on the Titans, 50.02% on the 10⁶-digit benchmark).

**Proof.** 3x+1 ≡ 0 (mod 4) ⟺ 3x ≡ 3 (mod 4) ⟺ x ≡ 1 (mod 4). ∎

---

## Remark (the "1:1:1 law" demystified)

In the unaccelerated walk, every compressed cycle contains **exactly one** division whose
result is odd — the last division of the cascade — and the even value just before it,
2·(odd), is precisely a 0b state. Hence for a trajectory started from an **odd** number,

$$\#\{\text{0b steps}\} = \#\{\text{odd steps}\} \quad \text{identically, for every trajectory}$$

(verified: difference 0 on 300 random 400-bit odd starts); for an **even** start the initial
descent contributes exactly one extra 0b state, so the count is #(odd steps) + 1 — which is why
the million-digit benchmark shows 7,997,861 versus 7,997,860. The celebrated "perfect 1:1:1
symmetry" is therefore this bookkeeping identity plus the average fact ν̄ ≈ 2 (which makes
#(0a) ≈ #(odd) on long trajectories). And ν̄ ≈ 2 is the classical ×3/4 drift heuristic — a
statistical law, not a per-trajectory theorem (the residue-class Markov chain of
THEORY_ERGODICITY_PART3, §4 makes this precise, with its scope honestly limited there).

---

## Theorem 8 (Exact bounded-horizon sieve)

**Statement.** For all sufficiently large members of a residue class, whether the trajectory
drops below its start within the first k compressed steps is fully determined by n mod 2^K with
K = ⌈k·log₂3⌉ + 1. Consequently the odd classes mod 2^K split into "guaranteed droppers" and
"survivors", and a record-hunting sieve that tests only the survivor classes misses no record
holder with stopping time > k at large scales. (For k = 7: K = 13, 452 survivor classes out of
4096 odd classes ≈ 5.5% of all integers; 27, 31, 47, 63, 127 all survive — verified.)

**Proof sketch** (shadow trajectory; cf. Addendum VIII §7). Write n = 2^K·h + r with h large.
While the cumulative halving count S_t stays below K, the low bits r evolve by their own
recursion and n_t = 3^t·h·2^{K−S_t} + r_t; in particular ν₂(3n_t+1) = ν₂(3r_t+1) is decided by
r alone. The drop condition n_t < n rewrites as (2^{S_t} − 3^t)·n > c_t, where
n_t = (3^t·n + c_t)/2^{S_t} and c_t = Σ_{j<t} 3^{t−1−j}·2^{S_j} depends only on the
class-determined valuation schedule. The sign of (2^{S_t} − 3^t) never degenerates (even vs odd),
so each class either has a finite drop threshold c_t/(2^{S_t} − 3^t) — all members above it drop
at that step — or never drops within k steps for large members. Probing r + 2^{K+300} therefore
separates the two kinds. ∎

**Exactness (computed).** For k = 7 the largest threshold among the 3644 dropper classes is
**319/13 ≈ 24.5** (class 379 mod 2¹³, at step 5). Hence every n ≥ 25 in a dropper class drops
below its start within 7 compressed steps, and numbers below 2¹³ = 8192 are simply tested
directly, without the sieve — which is exactly what the corrected `turbo_collatz_scanner.py`
does (first block: all odd numbers; elsewhere: survivor classes only). Combined with the
induction "everything smaller has already been checked", a completed scan of [1, N] is thus a
genuine verification of the conjecture on that range, not merely a record hunt.

**Empirical scope.** Verified directly: every odd n ≤ 2·10⁵ with stopping time > 7 lies in a
survivor class (11,036 such numbers, zero misses), all record holders ≤ 2·10⁶ lie in survivor
classes, and 20,000 random 60-bit members of dropper classes all drop within 7 steps. The
corrected scanner's 1…5·10⁶ run finds the true record holder 1,126,015 (141 steps) that the old
mod-384 filter skipped.

---

*These are the proved statements. The conjecture itself — that every trajectory reaches 1 —
remains open; the strongest rigorous result to date is T. Tao (2019), "Almost all orbits of
the Collatz map attain almost bounded values".*
