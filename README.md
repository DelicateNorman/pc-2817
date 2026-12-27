# PC-2817 — Exponential mixing of the three-mode energy cascade

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Six-page proof](submission/proof.pdf) · [Source](submission/proof.md) · [Independent checks and work log](log.md) · [Redacted session export](trace/session.jsonl) · [Manifest and omissions](trace/manifest.json) · [Original action index](trace/actions.jsonl) · [Diagnostic output](check_output.txt)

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

## Session export for the [inclusion request](https://github.com/OpenRSI-Foundation/physics-commons/issues/9154#issuecomment-8108689211)

The pc-trace/1 export covers PC-2817 work from two original sessions on 26 December 2026, in UTC. The five public model messages are in the original Chinese. Calls 14 and 17 (event numbers) contain the actual draft in two parts. Event 24 contains the eight wording and proof edits. Undoing template-string escaping and applying those literal replacements reproduces the submitted proof source byte for byte. Events 26–29 record the checks and their output; 33–34 include the independent argument and the file hashes. Events 37–45 come from a separate audit: the first tolerance allowed a wrong last digit, the next call tightened it and the new test rejected all three incorrect certificates. These were diagnostic controls, not a failure of the analytical proof.

The manifest describes the redactions, excerpts and source aliases. The proof and numerical files are unchanged from the [original submission](https://github.com/DelicateNorman/pc-2817/tree/2e171d1019de71387f3542ba5beb5dc8991de645). Both original sessions used OpenAI Codex (gpt-6.3-astra high); the redacted export and its checks used OpenAI Codex (gpt-6.3-astra xhigh), Python and the [Physics Commons checker](https://openrsi.foundation/openrsi-physics/trace/pc_trace.py).
