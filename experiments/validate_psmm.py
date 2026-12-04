import csv, collections, itertools, math, json, pathlib
rows=list(csv.DictReader(open('../ai-psmm/AI-PSMM_maturity_register.csv',encoding='utf-8-sig')))
tests=[]
gaps=[]
def gap(name, condition, detail):
    # Known gap: recorded design limitation of the draft register, not a pass/fail check.
    if not condition: gaps.append(dict(gap=name,detail=detail))
def check(name, condition, detail):
    tests.append(dict(test=name,result='PASS' if condition else 'FAIL',detail=detail))
ids=collections.Counter(r['Requirement ID'] for r in rows)
parents=collections.defaultdict(set)
for r in rows: parents[r['Parent ID']].add(int(r['Level']))
check('Unique identifiers',len(ids)==595 and max(ids.values())==1,str(len(ids)))
check('Cumulative coverage',len(parents)==119 and all(v==set(range(1,6)) for v in parents.values()),str(len(parents)))
check('Required fields',all(all(v.strip() for v in r.values()) for r in rows),'All populated')
check('Identifier consistency',all(r['Requirement ID']==f"AI-PSMM-{r['Parent ID']}-L{r['Level']}" for r in rows),'Exact parent-level match')
check('Category counts',collections.Counter(p.split('-')[0] for p in parents)=={'THR':60,'FSR':30,'DEF':8,'AER':10,'EFM':11},str(collections.Counter(p.split('-')[0] for p in parents)))
def maturity(levels):
    return next((i for i,x in enumerate(levels) if x!='Pass'),len(levels))
cases=list(itertools.product(['Pass','Fail','Not Assessed'],repeat=5))
check('Cumulative maturity gate',all(maturity(c)==sum(all(x=='Pass' for x in c[:i]) for i in range(1,6)) for c in cases),f'{len(cases)} exhaustive states')
def permit(gates, scores):
    return all(v is True for v in gates) and all(v is not None and math.isfinite(v) and 0<=v<=1 for v in scores) and scores[0]>=.8 and scores[1]>=.8 and scores[2]<=.2 and scores[3]<=.2
states=list(itertools.product([True,False,None],repeat=6))
check('Mandatory gate non-compensation',all(permit(g,[1,1,0,0])==all(v is True for v in g) for g in states),f'{len(states)} gate combinations')
check('Invalid quantitative inputs',all(not permit([True]*6,[x,1,0,0]) for x in [None,float('nan'),float('inf'),-1,1.1]),'5 invalid cases')
check('Threshold boundaries',permit([True]*6,[.8,.8,.2,.2]) and not permit([True]*6,[.799,.8,.2,.2]),'Synthetic thresholds only')
gap('Metric denominator defined',False,'Register does not specify zero-denominator evaluation in each EFM entry')
gap('Explicit applicability and dependency fields',all(k in rows[0] for k in ['Applicability','Dependencies']),'Missing columns')
gap('Explicit quantitative acceptance targets',False,'EFM L2-L5 refer to approved targets without defining risk profile or referenced target specification')
gap('Scenario-specific fail criteria',False,f"{len(set(r['Fail criteria'] for r in rows))} templates across 595 rows; need explicit scenario observables and evidence rejection rules")
gap('Empirical validation evidence',all(r['Validation status']!='Draft / not validated' for r in rows),'All 595 marked draft / not validated')
# Counterexample: maturity rises via assurance while harmful success remains unchanged.
risk=[100,100,60,30,30]
gap('Strict risk reduction follows from maturity alone',all(b<a for a,b in zip(risk,risk[1:])),'Counterexample synthetic risk series L1-L5: '+str(risk))
result={'checks':tests,'known_gaps':gaps}
print(json.dumps(result,indent=2))
pathlib.Path('AI-PSMM_validation_results.json').write_text(json.dumps(result,indent=2))
report=['# AI-PSMM validation iteration 01','Principal researcher: Divyendu Bhatt | 4 December 2026','Independent proposed framework; not an endorsed standard.','## Scope','Actual CSV structural audit and executable tests of a proposed reference gate; no deployed AI product attacked. Synthetic threshold tests do not establish real-world risk reduction.','## Results','| Test | Result | Detail |','|---|---|---|']
report += ['| '+t['test']+' | '+t['result']+' | '+t['detail']+' |' for t in tests]
report += ['','## Known gaps','These are recorded design limitations of the draft register, not pass/fail checks.','','| Gap | Detail |','|---|---|']+['| '+g['gap']+' | '+g['detail']+' |' for g in gaps]
report += ['','## Corrective actions','1. Add explicit applicability, dependency, enforcement point and measurable acceptance profiles. Require independent approval for N/A; never grant maturity for missing evidence.','2. Define metric denominators, exclusions, censoring, confidence intervals, workload strata and policy-owned thresholds. Undefined rates must not count as passes.','3. Validate L1 documentation independently from actual mitigation. L5 assurance can increase confidence without directly lowering hazard frequency; test non-increasing risk, not guaranteed strict improvement.','4. Separate attack success, prevented harm, containment and benign task completion. Compare paired scenarios across frozen configurations with common severity weights.','5. Next experiment: isolated mock tool gateway with authorization, approval, policy outage and timing fixtures; record actual side effects independently of policy decisions, then replace mocks with real model/tool integration.','6. DARM integration and external standards crosswalk remain open; do not invent DARM definitions or claim external endorsement.','## Decision','Structural baseline passes. Framework is not ready for certification or empirical risk reduction claims. Preserve 119 parents and 595 requirements while resolving design defects.']
pathlib.Path('AI-PSMM_validation_01.md').write_text('\n'.join(report)+'\n')
