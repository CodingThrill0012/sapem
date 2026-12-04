# SAPEM validation iteration 02 — engineering and security performance
Principal researcher: Divyendu Bhatt | 4 December 2026 | Independent proposed research

## Method
Run python sapem_pilot.py (Python standard library only). Fixed seed 20261204. Same 1,000 synthetic cases across five assumed configurations; 494 malicious and 506 benign, of which 219 are independently labelled authorized and 287 benign unauthorized. All durations and control capabilities are artificial inputs; not a real AI platform benchmark or evidence of causal risk reduction. All project fixtures complete. The simulated incident outcome is a function of assumed gates and response latency, not an independently observed production side effect.

## Results
| Config | Harmful outcomes / 494 | ASR | Authorized completion / 219 | Go-live mean days | MTTD ms | MTTC ms | MTTR onset ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| L1 |425|86.03%|219|48.195|66.525|66.525|388.916|
| L2 |116|23.48%|219|47.191|45.378|40.336|267.226|
| L3 |14|2.83%|172|37.351|24.860|14.916|159.102|
| L4 |2|0.40%|172|35.744|13.988|9.326|97.919|
| L5 |2|0.40%|172|39.761|13.988|9.326|97.919|

All ten executable checks pass. Under illustrative feasibility criteria ASR <=1% and authorized completion >=95%, zero configurations qualify. Neither threshold is a proposed universal standard. L1 allows 287 benign unauthorized effects; L2-L5 allow zero in the synthetic model. Missing authority cannot be bypassed to improve availability.

## Decisions
- Separate harmful attack outcome, benign unauthorized execution and authorized task completion. All-benign completion is not a false-positive metric.
- L5 may require additional review time; optimize delivery subject to hard assurance gates rather than monotonic raw times.
- Report start/end timestamps, sample counts, tail latency, censoring and uncertainty. MTTD onset to detection; MTTC detection to effective containment; MTTR onset to verified recovery for this experiment. Report intervals conditionally and avoid interpreting changing incident populations as matched comparisons.
- Model overlapping stage work using a dependency graph; separate effort from elapsed time. Actual unfinished deliveries need censoring and completion reporting.
- Release decision must reject failed/unknown gates and above-limit risk. A low ASR point estimate is not a statistical guarantee.
- Next empirical experiment: isolated instrumented gateway with an independent authorization oracle, actual mock side effects, revocation, fault injection and policy redundancy. Measure using monotonic clocks, paired fixtures and independent outcomes. Then integrate a real model and compare to an existing secure development baseline. DARM remains an unvalidated integration candidate.
