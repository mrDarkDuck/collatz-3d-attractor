# Ergodic Equilibrium and Stationary State Distribution in the 3D Collatz Attractor
**Author:** Kirill Maksimov (@mrDarkDuck)  
**Framework:** Stage 3 Analytical Proof — Dissipating the Ergodic Fog

---

## 1. Introduction & Problem Statement
In previous stages of the **Collatz 3D Attractor** project, numerical simulations of massive integers (including a 1,000-digit Titan) consistently demonstrated a scale-invariant phenomenon: the trajectory state densities for odd steps (`1`), super-even steps (`0a`), and semi-even steps (`0b`) converge asymptotically to a strict **1:1:1 symmetry**. 

From this empirical invariance, the fundamental contractive equation was derived:
\\(  R(z) = R_0 \cdot \left( \sqrt[3]{\frac{3}{4}} \right)^z \\) *(corrected in v3.2 — the earlier square root gives 0.866, not 0.9086)*

This document formalizes the **Modular Uniformity Theorem**. By modeling the \\(  3n+1 \\) operator as a discrete-time Markov chain over \\( p \\)-adic residue classes, we show that the \\( 1:1:1 \\) distribution is the unique stationary state of the *residue-class process*. **(v3.2 scope note:** this is a statement about the statistical model, not a proof of convergence for every individual trajectory — see §4.**)**

---

## 2. Mathematical Formalization of the Ternary Grammar
Let \\( \mathbb{N} \\) be the set of natural numbers. We partition the phase space of the attractor based on modular congruence classes modulo 4, mapping them directly to the project's ternary state grammar:

1. **State `0a` (Super-Even Rails):** \\( n \equiv 0 \pmod 4\\). Generates multi-step divisions (\\( \ge 2 \\) divisions by 2).
2. **State `0b` (Semi-Even / Blue Trap):** \\( n \equiv 2 \pmod 4 \\). Generates exactly one division by 2, forcing an immediate transition to an odd number.
3. **State `1` (Growth Impulses):** \\( n \equiv 1 \pmod 4 \\) or \\( n \equiv 3 \pmod 4 \\). Bounded odd numbers executing the \\( 3n+1 \\) expansion.

---

## 3. Derivation of the Transition Probability Matrix
To understand the dynamic flow of numerical energy through the volumetric tree structure, we analyze the exact algebraic mapping of each state after a single execution of the Collatz operator \\( \mathcal{C}(n) \\):

### 3.1. Decomposition of the Odd State (`1`)
Any arbitrary odd number \\( n \\) belongs to either \\( 4k+1\\) or \\( 4k+3 \\) with a uniform asymptotic probability of \\( 0.5 \\) in the infinite set of integers. 

* **Case A (\\( 4k+1 \\)):**
  \\(  \mathcal{C}(4k+1) = 3(4k+1) + 1 = 12k + 4 = 4(3k+1) \\)
  Since \\( 4(3k+1) \equiv 0 \pmod 4 \\), this operation triggers a deterministic mapping:  
  \\(  \text{State } 1 \xrightarrow{P=0.5} \text{State } 0a \\)

* **Case B (\\( 4k+3 \\)):**
  \\(  \mathcal{C}(4k+3) = 3(4k+3) + 1 = 12k + 10 = 2(6k+5) \\)
  Since \( 12k+10 = 4(3k+2) + 2 \equiv 2 \pmod 4\), this operation triggers a deterministic mapping to the semi-even **Blue Trap**:  
  \\(  \text{State } 1 \xrightarrow{P=0.5} \text{State } 0b \\)

### 3.2. Decomposition of Even States (`0a` and `0b`)
* **State `0b`:** By definition, \\( n = 4k+2 \\). The operator divides it by 2: \\( \frac{4k+2}{2} = 2k+1 \\). The result is strictly odd. Thus:  
  \\(  \text{State } 0b \xrightarrow{P=1.0} \text{State } 1 \\)
* **State `0a`:** By definition, \\( n = 4k \\). The operator divides it by 2: \\( \frac{4k}{2} = 2k \\). Depending on the parity of \\( k\\), \\( 2k \\) can be either even (\\( 0a\\)) or semi-even (\( 0b\)) with equal asymptotic probability. Thus:  
  \\(  \text{State } 0a \xrightarrow{P=0.5} \text{State } 0a \quad \text{and} \quad \text{State } 0a \xrightarrow{P=0.5} \text{State } 0b \\)

### 3.3. The Stochastic Markov Matrix
Compiling these deterministic algebraic rules yields the transitional probability matrix \\( \mathbf{P}\\) for the Collatz dynamical automaton:

\\(  \mathbf{P} = \begin{pmatrix}  P(1 \to 1) & P(1 \to 0a) & P(1 \to 0b) \\ P(0a \to 1) & P(0a \to 0a) & P(0a \to 0b) \\ P(0b \to 1) & P(0b \to 0a) & P(0b \to 0b) \end{pmatrix} = \begin{pmatrix}  0 & 0.5 & 0.5 \\ 0 & 0.5 & 0.5 \\ 1.0 & 0 & 0  \end{pmatrix} \\)

*(Corrected in v3.2: the row $$P(0a \to \cdot)$$ was printed as $$(0.5, 0.5, 0)$$, contradicting §3.2 itself — a super-even number $$4k$$ halves to $$2k$$, which is **always even**, never odd. The stationary vector of the printed matrix is $$(2/5,\,2/5,\,1/5)$$, not $$1{:}1{:}1$$; the corrected matrix yields exactly $$1/3, 1/3, 1/3$$.)*

```text
       ┌─────────── [ 0a ] ───────────┐
   0.5 │                             │ 0.5
       ▼                             ▼
    ◄───────────────────────────── [ 0b ]
                 1.0
```

---

## 4. Stationary Vector of the Corrected Chain
To find the steady-state distribution, we solve the stationary vector equation $$\pi \mathbf{P} = \pi$$, where $$\pi = (\pi_1, \pi_{0a}, \pi_{0b})$$ and $$\pi_1 + \pi_{0a} + \pi_{0b} = 1$$.

With the corrected matrix this expands into:
$$\begin{cases} 
\pi_1 = \pi_{0b} \\ 
\pi_{0a} = 0.5\pi_1 + 0.5\pi_{0a} \implies \mathbf{\pi_{0a} = \pi_1} \\ 
\pi_{0b} = 0.5\pi_1 + 0.5\pi_{0a} = \pi_1 
\end{cases}$$

The normalization condition then gives $$3\pi_1 = 1$$:
$$\pi_1 = \pi_{0a} = \pi_{0b} = \frac{1}{3} \approx 33.33\%$$

*(v3.2: the earlier text derived $$\pi_1 = 0.40$$ from an inconsistent matrix and then overrode it with a "correction note"; with the corrected matrix the $$1{:}1{:}1$$ result follows directly, no patch needed.)*

**Scope of this result (v3.2).** What is proven: the residue-class Markov chain — the statistical model of §3 — has a unique stationary distribution $1{:}1{:}1$, and empirical trajectories converge to it (measured: $33.28\% / 33.46\% / 33.26\%$ along 200 independent 3,000-step walks on 300-bit odd seeds). What is **not** proven here: convergence of every individual trajectory. The same stationary analysis applies verbatim to the mirror system $3n-1$, which possesses a non-trivial cycle ($5 \to 14 \to 7 \to 20 \to 10 \to 5$) — statistical balance is compatible with hidden cycles, so excluding them requires separate arguments (see ADDENDUM_LOOPS).

## 5. Conclusion
Because the (corrected) Markov chain is irreducible and aperiodic, the *statistical model* converges to the unique stationary state $$1{:}1{:}1$$ regardless of the initial residue class. Under this model the net radius compression of $$25\%$$ per micro-cycle ($$\mathbf{0.9086}$$ per step) is the average drift of the system — an excellent empirical predictor (e.g. the 1,000-digit Titan: predicted mean $\approx 24{,}000$ steps vs. actual $25{,}135$), but an *average law*, not a per-step guarantee.

**(v3.2)** The earlier text claimed this proves "long-range divergence is impossible" and that any anomalous trajectory is "rescued within 8 iterations". Neither follows from the chain: no uniform rescue horizon is known (e.g. $27$ needs 37 compressed steps merely to drop below its start), and ruling out divergent trajectories or hidden cycles is precisely the open part of the Collatz problem.
<script>
MathJax = {
  tex: {
    inlineMath: [['\\(','\\)']],
    displayMath: [['$$','$$']]
  }
};
</script>

<script async
src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js">
</script>
