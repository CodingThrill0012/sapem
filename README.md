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
| `docs/validation-01.md` | Validation iteration 01: structural audit of the 595-entry register and reference gate tests (9 structural checks pass; 6 known gaps recorded with corrective actions) |
| `docs/validation-02.md` | Validation iteration 02: engineering and security performance pilot |
| `experiments/sapem_pilot.py` | Synthetic paired experiment, Python standard library only, fixed seed |
| `experiments/SAPEM_pilot_results.json` | Output of the pilot |
| `experiments/validate_psmm.py` | Validation 01 script, reads the register in `ai-psmm/` |
| `ai-psmm/AI-PSMM_maturity_register.csv` | The 595-entry draft AI-PSMM maturity register |
| `ai-psmm/AI-PSMM_Level_1.md` | Level 1 specification, 119 elements |
| `report/SAPEM_Research_Report.docx` | Word version of the research report |

## Reproducing the pilot

```bash
cd experiments
python3 sapem_pilot.py      # validation 02 pilot
python3 validate_psmm.py    # validation 01 audit
```

The script uses a fixed seed (20261204) and writes `SAPEM_pilot_results.json` to the current directory. The committed results were checked to reproduce exactly.

## Limitations

- The pilot uses artificial durations and control capabilities. It is not a benchmark of a real AI platform and does not show real-world risk reduction.
- Under the pilot's illustrative feasibility criteria, no configuration qualifies. Those criteria are not proposed standards.
- The draft AI-PSMM requirements are not independently validated.
- The comparison with existing work is preliminary, not a formal novelty search or clause-level crosswalk.
- `docs/SAPEM.md` says to run the scripts from one directory and names its files differently (README.md, and the CSV beside it). In this repository the scripts are in `experiments/` and the register is in `ai-psmm/`.

## Licence

- Code (`experiments/*.py`): Apache License 2.0, see `LICENSE`.
- Documents, register and report: CC BY 4.0, see `LICENSE-docs.md`.
- Copyright 2026 Divyendu Bhatt. The names "SAPEM" and "AI-PSMM" identify this research; see `NOTICE`.

## How to cite

Divyendu Bhatt. *SAPEM: Secure AI Platform Engineering Methodology* (independent research proposal), 4 December 2026. GitHub: CodingThrill0012/sapem.
