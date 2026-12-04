# SAPEM: Secure AI Platform Engineering Methodology

**Principal researcher:** Divyendu Bhatt
**Research baseline:** 4 December 2026
**Status:** Independent research proposal. Not an adopted standard, certification scheme or OWASP-endorsed project.

SAPEM is a proposed vendor-neutral engineering methodology for designing, building, operating and independently verifying secure AI platforms. It aims to produce measurable security outcomes, predictable delivery and evidence-backed assurance. AI-PSMM is its maturity assessment component.

**Research question:** can an integrated lifecycle, risk-driven architecture, mathematical security invariants and an evidence-based release process measurably improve security and engineering efficiency compared with established secure development practices?

## Contents

| Path | What it is |
|---|---|
| `docs/SAPEM.md` | The full methodology: lifecycle and gates, eight-layer reference architecture, atomic execution contract, proof obligations, AI-PSMM maturity specification, measurement (ESPM), threat registers and validation programme |
| `docs/validation-02.md` | Validation iteration 02: engineering and security performance pilot |
| `experiments/sapem_pilot.py` | Synthetic paired experiment, Python standard library only, fixed seed |
| `experiments/SAPEM_pilot_results.json` | Output of the pilot |

## Reproducing the pilot

```bash
cd experiments
python3 sapem_pilot.py
```

The script uses a fixed seed (20261204) and writes `SAPEM_pilot_results.json` to the current directory. The committed results were checked to reproduce exactly.

## Limitations

- The pilot uses artificial durations and control capabilities. It is not a benchmark of a real AI platform and does not show real-world risk reduction.
- Under the pilot's illustrative feasibility criteria, no configuration qualifies. Those criteria are not proposed standards.
- The draft AI-PSMM requirements are not independently validated.
- The comparison with existing work is preliminary, not a formal novelty search or clause-level crosswalk.
- `docs/SAPEM.md` refers to a `validate_psmm.py` script (validation 01) that is not included in this repository yet.

No licence has been chosen. All rights reserved until one is added.
