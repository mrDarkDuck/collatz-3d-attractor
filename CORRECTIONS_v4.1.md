# 📋 CORRECTIONS v4.1.0 — Independent Audit Changelog / Реестр исправлений

**Date / Дата:** 2026-11-29
**Scope / Объём:** all documents and verification scripts of `collatz-3d-attractor`
**Method / Метод:** every claim below was re-derived and recomputed by an independent auditor
with fresh code (not reusing the repository's own simulators). Verified statements are marked
**VERIFIED**, false statements **FALSE**, non-reproducible numbers **NOT REPRODUCED**.
/ Все пункты перепроверены независимым кодом, не использующим симуляторы репозитория.

---

## English

### A. False statements corrected (with counterexamples)

| # | File | Original claim | Verdict | v4.1 correction |
|---|------|----------------|---------|-----------------|
| 1 | README.md §"Algebraic Trap" | `0b` **always** → `0a` | **FALSE**: 6 → 3 → 10, 14 → 7 → 22, 22 → 11 → 34 | Fractal depth law: n ≡ 2^{d+1}−2 (mod 2^{d+2}) ⇒ exactly d blue loops; frequency 1/2^d. **VERIFIED** (0 violations up to 4·10⁵) — matches ADDENDUM_BLUE_TRAP |
| 2 | README.md §"3D Shell" | loops "quantized by the Fibonacci sequence" | unsupported | replaced by the geometric 1/2^d law |
| 3 | MANIFEST_PART2 §4 | 2⁵⁰⁰−1 avoids `0a` "capped at 2 steps" | **FALSE**: 999 steps, 500 growth steps, ×1.1·10⁸⁸ | corrected; the "2.61 steps per orbit" loop-exclusion argument withdrawn; pointer to Addendum VII (Mersenne limit), which had it right |
| 4 | ADDENDUM_AVALANCHE | k trailing ones ⇒ ≥ k+1 trailing zeros in 3x+1 | **FALSE**: 7 → 22, 127 → 382 (one zero each) | exact mechanics: for k ≥ 2, 3x+1 = 2·(odd) has exactly one trailing zero; the burning of the ones-block happens one one per compressed cycle |
| 5 | THEORY_ERGODICITY_PART3 | printed transition matrix | **inconsistent**: row (0a→1)=0.5 contradicts its own §3.2; stationary vector = (2/5, 2/5, 1/5) ≠ 1:1:1 | matrix row corrected to (0, 0.5, 0.5); 1:1:1 now derived cleanly, no "correction note" hack; scope note added: the same chain with 1:1:1 describes 3n−1, which **has** a non-trivial cycle (5→14→7→20→10→5) ⇒ statistics ≠ convergence proof |
| 6 | ADDENDUM_LYAPUNOV | V(out) < V(in) for **all** immersion depths | **FALSE**: 62 → 121, 94 → 121, 254 → 1093; classes 30, 62 (mod 64); 9.67% of `0b` ≤ 10⁵ fail | theorem restricted to the depth-1 family (8m+2); V(n)=log₂n restated as statistical drift |
| 7 | ADDENDUM_CONVERGENCE, MANIFEST_PART6 | confluence density D = 1.0000 | **artifact**: the counted set {20,10,5,16,8,4,2,1} contains the terminal loop | honest metrics: **93.86%** pass through node 20 (n ≤ 10⁴), 93.7% (n ≤ 2·10⁵); D = 1 ≡ the conjecture itself, **not proven** |
| 8 | MANIFEST_PART5 | "absolute lifespan limit" z_max = 7.23·B₀ | **FALSE as a bound**: own Titan exceeded it (25,135 > 24,018) | reworded as the **mean** prediction; Titan = mean + 4.7% (ordinary fluctuation) |
| 9 | MANIFEST_PART7, WHITE_PAPER | rogue captured by Node 20 "within 8 steps" | **FALSE**: 27 needs 37 compressed steps to drop below start | retracted; kept the true fact: the first-k parity schedule is decided by n mod 2^{⌈k·log₂3⌉+1} |
| 10 | WHITE_PAPER Stage 3 / THEORY_ERGODICITY_PART3 | contraction written as (∛4)^z and (√(3/4))^z | typos (1.587 and 0.866 instead of 0.9086) | unified to (∛(3/4))^z |
| 11 | README (EN/RU) | "asymmetric cipher" | misleading (the "key" is the parity-step log; no trapdoor, no security claim survivable) | rebranded: educational reversible permutation |

### B. Numbers that did not reproduce (corrected)

| # | File | Quoted | Independent recomputation |
|---|------|--------|---------------------------|
| 12 | ADDENDUM_7 §4.2 | 2³⁰⁰⁰−1: 21,673 cycles, mean ν = 1.7234 | **15,563 cycles, mean ν = 1.7777** (peak layer 4754 — confirmed) |
| 13 | ADDENDUM_9 §6 | 65/41 adversarial n₀ = 36 057 056 445 775 749 235 (Σν=65, peak 1.24×, 343 steps) | that integer does **not** have the stated properties (Σν=75, peak 1.50×, 150 steps); correct Sturmian n₀ via 2-adic inversion: **336 973 935 266 980 513** (Σν(41)=65 exactly, peak 1.00×, 201 compressed steps to 1) |

### C. Scripts fixed

| # | Script | Problem | Fix |
|---|--------|---------|-----|
| 14 | turbo_collatz_scanner.py | hardcoded mod-384 sieve missed record trajectories (27, 31, 47, 63, 127, …); "293.8M/sec" counted sieved-out numbers | exact bounded-horizon sieve computed from first principles (drop-within-d ⇔ n mod 2^{⌈d·log₂3⌉+1}); honest "tested/sec" metrics; self-check that 27/31/47/63/127 are included |
| 15 | range_sieve_scanner.py | 12m+11 filter misses **every** stopping-time record below 2·10⁶ (3, 7, 27, 703, …); early-stop mode was labeled "verification" | scans all odd numbers by default; 12m+11 labeled as ascent-corridor family study; early-stop labeled "not a full check to 1" |
| 16 | simulator_lyapunov_en.py | printed "theorem formally proven" while ~9.7% of cases fail | reports failures, examples, and failing residue classes; honest conclusion |
| 17 | simulator_convergence_en.py | counted {20,10,5,16,8,4,2,1} ⇒ trivially 100% | counts {20,10,5}; prints honest ~93.8% and the note that D=1 ≡ the conjecture |

### C2. Final polish (second pass, same audit)

| # | Item | Fix |
|---|------|-----|
| 18 | MANIFEST_PART6.md (EN) | 99.99% → 99.96%; "attracting fixed points" and "only one global drain" reworded honestly (mirror of the RU fix) |
| 19 | turbo_collatz_scanner.py | the first block [0, 2¹³) is now tested **directly** (all odd numbers, no sieve). Combined with the computed drop thresholds — the largest among the 3644 dropper classes is 319/13 ≈ 24.5 — every member n ≥ 25 of a dropper class provably drops within 7 compressed steps, so a completed scan of [1, N] (early stop at curr < n) is a **genuine verification** of that range by strong induction (a drop to m < n merges the trajectory with an already-verified one), not just a record hunt |
| 20 | THEOREMS.md | Theorem 2 proof rewritten cleanly (valuation argument on N = v+2: each blue loop maps N ↦ 3N/2, so d = ν₂(n+2) − 1); Theorem 4 completed with the **mirror family** (odd x ≡ 1 mod 3): x ≡ 2^{L+1}u₀ − 1 (mod 3·2^{L+2}), u₀ = 1 for even L, 5 for odd L (classes 1 mod 12, 19 mod 24, 7 mod 48, 79 mod 96, …) — verified on all 133,333 odd 3∤x ≤ 4·10⁵; the 0b-count identity refined (odd starts: exact equality; even starts: +1 — which explains 7,997,861 vs 7,997,860 in the million-digit benchmark); Theorem 8 got exact drop thresholds and the direct-testing clause |
| 21 | ADDENDUM_8 (EN+RU) | §6.1 marked as covering only the 6k+5 half; the mirror family for 6k+1 documented (as above) |
| 22 | README (EN+RU) | "Practical Applications" section marked speculative (collision-free hashing and lossless compression of arbitrary data are impossible by pigeonhole, and not implemented); "archived as a verified research baseline" → "maintained as a corrected empirical baseline"; the closing conclusion tagged as empirical, not a proof |
| 23 | cryptosiphon_v1_en/ru.py, simulator_4habr.py, avalanche_test.py.py | honest banners added: educational reversible permutation whose "key" is the parity log (deterministic function of the plaintext — no key pair, no security); avalanche_test.py.py tests a **stub** function, and its NIST-style tests use 12,800 bits (statistically insignificant; NIST requires ≥ 10⁶) |
| 24 | simulator_lyapunov_ru.py, simulator_convergence_ru.py | RU twins of the corrected simulators brought in line (honest failure reporting with classes 30/62 mod 64; confluence counted through {20,10,5}) |

### D. What was checked and is correct (kept)

* Benchmark numbers reproduce **exactly** (independent recomputation, incl. a self-tested
  chunked big-integer algorithm): 1,000-digit Titan = 25,135 steps; 4,000-digit number =
  65,365 divisions, 49.8% interception; **1,000,000-digit benchmark: 23,996,096 steps,
  8,000,375 / 7,997,861 / 4,000,303 / 15,998,236 — all exact**.
* Hub passage: 93.86% / 94.00% / 94.00% through 20/10/5 (n ≤ 10⁴) — confirmed.
* Blue-trap depth congruence and 1/2^d distribution — confirmed (0 violations ≤ 4·10⁵).
* Mod-3 exclusion; local maxima only in 2 (mod 3); ascent-corridor formula n_L(m) — confirmed.
* 3n+ε cycle algebra n₀ = ε·C_t/(2^S−3^t) and the resonant-cycle tables (ε = 5, 7, 13, 23, 37, −1) — confirmed.
* Mersenne ascent table (2^m−1: peaks 7/15/31/78/157) — confirmed.

### E. Still open / not yet re-verified

* README "92-digit titan" numbers (639 vs 1,317, 49.8%) — plausible and internally consistent, not independently re-verified.
* ADDENDUM_8 §7 collision statistics (228,993 sweeps) and §8 R₁-supermartingale percentages — not re-verified.
* ADDENDUM_9 §6 row 485/306 — not re-verified.
* **3N_1.pdf** (the June 2026 preprint in the repo root) predates the audit and still contains
  the retracted claims (the inconsistent matrix of eq. 2, the 8-step capture horizon, the
  "absolute" lifespan limit, D = 1.0000). Kept for history only — superseded by this changelog
  and THEOREMS.md; do not cite it.
* **.zenodo.json** added (v4.1): deterministic Zenodo metadata (creators, license, keywords,
  corrected-edition description) for the GitHub-release auto-archiving.
* ~~RU mirrors~~ — **done in v4.1**: PART2_RU, PART5_RU, PART6_RU (99.99% → 99.96%), PART7_RU
  (including the same matrix fix), THEORY_ERGODICITY_PART3_RU, AVALANCHE_RU, LYAPUNOV_RU,
  CONVERGENCE_RU, WHITE_PAPER_RU; honest scope notes added to PART4/8/9 and ADDENDUM_LOOPS in
  both languages; the proved lemmas are collected with full proofs in THEOREMS.md; the
  corrected sieve verified to miss zero long-stopping-time odd numbers ≤ 2·10⁵ (11,036
  checked) and to contain all record holders ≤ 2·10⁶.

### F. Honest bottom line

The project is a **statistical drift model + visualization with several correct elementary
lemmas** — not a proof of the Collatz conjecture. The drift model predicts mean behavior
(≈ 7.23·log₂n steps) in excellent agreement with simulation; global convergence for every
starting number remains open. The strongest rigorous result to date is
T. Tao (2019), *Almost all orbits of the Collatz map attain almost bounded values*.

---

## Русский (кратко)

**А. Ложные утверждения исправлены:** «0b всегда → 0a» (контрпримеры 6, 14, 22) → фрактальный закон глубины 1/2^d; «2⁵⁰⁰−1 держится 2 шага» → на самом деле 999 шагов / 500 подъёмов; «k единиц → k+1 нулей» → ровно один ноль при k ≥ 2; матрица Этапа 3 (стационар (2/5,2/5,1/5)) → исправлена, 1:1:1 выведена заново, добавлено предупреждение, что 3n−1 с тем же балансом имеет нетривиальный цикл; «Ляпунов для всех глубин» → 9.67% нарушений (62→121), только глубина 1; «D = 100%» → артефакт подсчёта, честно 93.86% через узел 20; «абсолютный предел 7.23·B₀» → средняя оценка (Титан превысил на 4.7%); «захват за 8 шагов» → отозвано; «асимметричный шифр» → учебная перестановка.

**Б. Не воспроизвёлось:** 2³⁰⁰⁰−1: 21,673 → **15,563** циклов, ν̄ 1.7234 → **1.7777**; «Sturmian» число 36 057 056 445 775 749 235 → заменено на **336 973 935 266 980 513** (Σν=65, 201 шаг).

**В. Скрипты починены:** точное решето вместо mod-384 (проверка: 27/31/47/63/127 попадают); сканер 12m+11 больше не выдаёт себя за решето рекордов и по умолчанию сканирует все нечётные; Ляпунов-скрипт честно печатает нарушения; convergence-скрипт считает проход через {20,10,5}.

**Г. Подтвердилось и сохранено:** все бенчмарки (включая миллионозначный — совпадение до единицы), проценты хабов, теоремы mod-3/пиков/коридоров, алгебра циклов 3n+ε, таблица Мерсенна.

**Д. Честный итог:** проект — дрейфовая модель + визуализация + несколько верных лемм; гипотеза Коллатца не доказана (сильнейший строгий результат — Tao 2019).

**Е. Пометки:** **3N_1.pdf** (препринт июня 2026 в корне репозитория) устарел — содержит отозванные утверждения (несогласованная матрица, «горизонт 8 шагов», «абсолютный» предел жизни, D = 1.0000), оставлен для истории; актуальны этот changelog и THEOREMS.md. Добавлен **.zenodo.json** — детерминированные метаданные (автор, лицензия, ключевые слова, описание) для автозаписи Zenodo при публикации релиза.
