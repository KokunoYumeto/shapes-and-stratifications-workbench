# Programs of the paper "Grothendieck's prime carrier ateliers are exactly the atlases of admissible set figures that contain their principal subfigures"

Ten Python programs check the finite examples of the paper exhaustively. They were written by GPT-6 Astra (OpenAI), ChatGPT Pro mode:
the five in `paper07/` in the run that wrote the main text (November 2026), the five in `sa21/` in the earlier study of cote 156
(19 November 2026). Claude Fable 5.2 (Anthropic) at effort max reran them on 16 December 2026, and Claude Opus 5.5 (Anthropic) at effort
max reran them the same day in a fresh copy (Python 3.13; `sympy` is needed for the torus program), with the same output apart from
timings. Each `*.out.txt` is that output.

How to run: from this folder, `python paper07/<name>.py` for each paper07 program (`paper07_optional_order_certificates.py` also takes
`--json FILE`); for the sa21 programs, run them with `sa21/` on the module path (`literal_systems.py` imports `core_models.py` and
`finite_axioms.py`), for example `cd sa21 && python literal_systems.py`. The torus program writes `notes/paper07_torus_55_independent.json`.

| program | what it checks | statements |
|---|---|---|
| paper07/check_interval_orthoset_independent.py | the interval classification on every poset with at most five elements | Theorem 1.1 |
| paper07/check_paper07_eight_symbol_independent.py | the eight-symbol orthoset: twenty supports, normal, not orthomodular | Counterexample 5.1 |
| paper07/check_paper07_cograph_counterexample_independent.py | the five-point example: Boolean supports on a graph that is not a cograph | Proposition 5.5 |
| paper07/check_paper07_torus_55_independent.py | the 55-cell complex: boundary ranks 8 and 17, Betti numbers (1,2,1), all 55 vertex-link tests | Counterexample 8.3 |
| paper07/paper07_optional_order_certificates.py | the finite carrier models of Section 5 | Counterexamples 5.15-5.18 and 5.20 |
| sa21/core_models.py | the extension, gluing, L6, weak primed and spatial-separation models | Counterexamples A.9, A.10, A.11, A.17, A.28 |
| sa21/literal_systems.py | M3, the literal At* list, the missing transitivity of 156-8/16-17, the Cont counterexample | Counterexamples A.3, A.8, A.20, A.22 |
| sa21/finite_axioms.py | the seven-stratum model for At 9_Sigma + At 10 without At 12 | Counterexample A.16 |
| sa21/legacy_subdivision.py | the C-carriers model, primitive subdivision, the two-stratum C1-C8 chain | Counterexamples A.24 and A.27 |
| sa21/connectedness.py | all admissible elementary families on at most four points and their incidence components | Theorem B.1, the table after Corollary B.2 |

The texts are dedicated to the public domain under CC0 1.0.
