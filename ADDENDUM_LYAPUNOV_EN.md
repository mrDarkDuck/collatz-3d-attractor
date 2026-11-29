# Theoretical Addendum: The Lyapunov Function and Rigid Energy Dissipation

**Project Author:** Kirill Maksimov (GitHub: `@mrDarkDuck`)   
**Status:** Official justification for the physical and geometric terminology utilized across the project. Elevates terms such as "energy", "vortex", and "space compression" from metaphors into a formal stability theorem of dynamic systems.

## 📐 Mathematical Formulation of Lyapunov Stability
According to stability theory, physics-based terms representing dissipation (energy loss) within a discrete dynamical system are strictly valid if and only if there exists a scalar Lyapunov function $$V(n)$$ satisfying the condition:
$$V(T(n)) < V(n) \quad \forall n > 1$$

Because the Collatz operator permits local spikes during odd steps, a simple step-by-step Lyapunov function is impossible. This addendum resolves the roadblock by defining a **macro-step stability function** mapped directly to the fractal loops of the Blue Trap ($$0b \to 1 \to 0a$$).

We define the system's energy function as its binary scale (entropy capacity):
$$V(n) = \log_2(n)$$

## 🌀 Where the Lyapunov Inequality Actually Holds
For the depth-$$d=1$$ family ($$8m+2$$, half of all $$0b$$ numbers), the macro-step exit is
$$n_{\text{output}} = \frac{3 \cdot \frac{8m+2}{2} + 1}{4} = \frac{12m+4}{4} = 3m+1$$

Comparing logarithmic potentials:
$$V(n_{\text{output}}) = \log_2(3m+1) < \log_2(8m+2) = V(n_{\text{input}}) \quad \forall m \ge 1$$

## ⚠️ Correction (v3.2): the inequality does NOT extend to all immersion depths
The previous text extended the inequality to *every* fractal immersion depth $$d$$. That generalization is false: for $$d \ge 2$$ the exit can exceed the entry. Counterexamples (verified, and reproduced by `simulator_lyapunov_en.py` itself): $$62 \to \dots \to 121$$, $$94 \to \dots \to 121$$, $$254 \to \dots \to 1093$$; the failing classes include $$n \equiv 30$$ and $$n \equiv 62 \pmod{64}$$, and for $$0b$$ numbers below $$10^5$$ about **9.67%** end their first green framework *above* the entry point.

Therefore $$V(n) = \log_2(n)$$ is **not** a per-macro-step Lyapunov function for the full system, and words like "gravity" or "vortex compression" remain statistical metaphors: what holds is the *expected* negative drift per compressed cycle ($\log_2 3 - 2 \approx -0.415$ bits), a statement about averages. A genuine monotone invariant for every trajectory is not known — that is part of the open problem.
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
