# PC-2817 — Exponential mixing of the three-mode energy cascade

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Six-page proof](submission/proof.pdf) · [Source](submission/proof.md) · [Independent checks and work log](log.md) · [Selected timestamped actions](trace/actions.jsonl) · [Diagnostic output](check_output.txt)

We prove the requested exponential total variation convergence for every positive damping and every pair of positive bath temperatures, including equal temperatures, with the phase-noise weight in the question. The prefactor is bounded by a constant times one plus a small exponential of total action and a negative power of the middle action. The rate need not be uniform in the bath parameters.

The proof is analytic. The supplemental Python 3 script checks generator identities symbolically and computes independent angle averages. It uses SymPy 1.14 and mpmath 1.3. To run the checks and rebuild the paper with Pandoc and pdfLaTeX from this directory, use

```sh
python3 -B submission/check.py
pandoc -V fontfamily=amsfonts submission/proof.md -o submission/proof.pdf
```

## Sources

* [Physics Commons PC-2817](https://openrsi.foundation/openrsi-physics/commons/p/PC-002817/)
* Z. Hani, Y. Li, A. Nahmod and G. Staffilani, [Non-equilibrium steady state for a three-mode energy cascade model](https://arxiv.org/abs/2505.16018v1), Eq. (1.8), Theorem 1 and Sections 4–6.
* M. Hairer and J. C. Mattingly, [Yet another look at Harris' ergodic theorem for Markov chains](https://arxiv.org/abs/0810.2777), Theorem 1.2.

Tools included OpenAI Codex (gpt-6.3-astra high), Python, SymPy, mpmath, Pandoc, pdfLaTeX, Poppler and GitHub tools.
