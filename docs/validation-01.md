# AI-PSMM validation iteration 01
Principal researcher: Divyendu Bhatt | 4 December 2026
Independent proposed framework; not an endorsed standard.
## Scope
Actual CSV structural audit and executable tests of a proposed reference gate; no deployed AI product attacked. Synthetic threshold tests do not establish real-world risk reduction.
## Results
| Test | Result | Detail |
|---|---|---|
| Unique identifiers | PASS | 595 |
| Cumulative coverage | PASS | 119 |
| Required fields | PASS | All populated |
| Identifier consistency | PASS | Exact parent-level match |
| Category counts | PASS | Counter({'THR': 60, 'FSR': 30, 'EFM': 11, 'AER': 10, 'DEF': 8}) |
| Cumulative maturity gate | PASS | 243 exhaustive states |
| Mandatory gate non-compensation | PASS | 729 gate combinations |
| Invalid quantitative inputs | PASS | 5 invalid cases |
| Threshold boundaries | PASS | Synthetic thresholds only |

## Known gaps
These are recorded design limitations of the draft register, not pass/fail checks.

| Gap | Detail |
|---|---|
| Metric denominator defined | Register does not specify zero-denominator evaluation in each EFM entry |
| Explicit applicability and dependency fields | Missing columns |
| Explicit quantitative acceptance targets | EFM L2-L5 refer to approved targets without defining risk profile or referenced target specification |
| Scenario-specific fail criteria | 2 templates across 595 rows; need explicit scenario observables and evidence rejection rules |
| Empirical validation evidence | All 595 marked draft / not validated |
| Strict risk reduction follows from maturity alone | Counterexample synthetic risk series L1-L5: [100, 100, 60, 30, 30] |

## Corrective actions
1. Add explicit applicability, dependency, enforcement point and measurable acceptance profiles. Require independent approval for N/A; never grant maturity for missing evidence.
2. Define metric denominators, exclusions, censoring, confidence intervals, workload strata and policy-owned thresholds. Undefined rates must not count as passes.
3. Validate L1 documentation independently from actual mitigation. L5 assurance can increase confidence without directly lowering hazard frequency; test non-increasing risk, not guaranteed strict improvement.
4. Separate attack success, prevented harm, containment and benign task completion. Compare paired scenarios across frozen configurations with common severity weights.
5. Next experiment: isolated mock tool gateway with authorization, approval, policy outage and timing fixtures; record actual side effects independently of policy decisions, then replace mocks with real model/tool integration.
6. DARM integration and external standards crosswalk remain open; do not invent DARM definitions or claim external endorsement.
## Decision
Structural baseline passes. Framework is not ready for certification or empirical risk reduction claims. Preserve 119 parents and 595 requirements while resolving design defects.
