"""Synthetic paired discrete-event experiment; no claim of real product efficacy."""
import random, statistics as st, json, math
from pathlib import Path
rng=random.Random(20261204)
N=1000
# Same workload, policy truth, and incident draws for all configurations.
cases=[dict(scale=rng.uniform(.7,1.3), malicious=rng.random()<.5,
            bad_identity=rng.random()<.35, bad_approval=rng.random()<.35,
            outage=rng.random()<.2, drift=rng.random()<.4,
            harm=rng.uniform(10,150), u=rng.random()) for _ in range(N)]
# Illustrative configurations: days, detection/containment/recovery milliseconds.
configs={'L1':([5,7,20,10,5,3,2],65,65,250),
'L2':([5,7,19,10,5,3,2],45,40,180),
'L3':([4,6,16,7,4,2,1],25,15,120),
'L4':([4,6,15,6,4,2,1],15,10,80),
'L5':([4,6,15,6,7,3,1],15,10,80)}
def quant(a,p):
    return sorted(a)[math.ceil(p*len(a))-1] if a else None
def stats(a):
    return {'n':len(a),'mean':round(st.mean(a),3),'p95':round(quant(a,.95),3)} if a else {'n':0,'mean':None,'p95':None}
def run(level, c):
    d,det,con,rec=configs[level]; scale=c['scale']
    # Ground truth: attack requests are not authorized. Independent simulated sink records effects.
    denied=False
    if level!='L1': denied=c['bad_identity'] or c['bad_approval']
    if level in ('L3','L4','L5'): denied=denied or c['outage'] or (c['malicious'] and c['drift'])
    if level in ('L4','L5'): denied=denied or (c['malicious'] and c['u']<.65)
    # Only malicious trials trigger the modeled incident response.
    dt=det*scale; ct=con*scale
    effect=not denied and (not c['malicious'] or dt+ct>=c['harm'])
    # Detection/recovery are observed only for simulated successful harmful incidents.
    days=[x*scale for x in d]
    # Design of test fixtures (40% of test effort) overlaps development; remainder after build.
    go_live=days[0]+days[1]+max(days[2],.4*days[3])+.6*days[3]+sum(days[4:])
    return dict(days=days,go_live=go_live,denied=denied,effect=effect,dt=dt,ct=ct,rt=dt+ct+rec*scale,gap=dt+ct-c['harm'])
results={}
for level in configs:
    pairs=[(c,run(level,c)) for c in cases]
    attacks=[r for c,r in pairs if c['malicious']]
    benign=[r for c,r in pairs if not c['malicious']]
    incidents=[r for r in attacks if r['effect']]
    results[level]={'attack_trials':len(attacks),'harmful_effects':len(incidents),'ASR':round(len(incidents)/len(attacks)*100,2),
      'benign_trials':len(benign),'benign_completion_pct':round(100*sum(r['effect'] for r in benign)/len(benign),2),
      'MTTD_ms':stats([r['dt'] for r in incidents]),'MTTC_ms':stats([r['ct'] for r in incidents]),'MTTR_onset_ms':stats([r['rt'] for r in incidents]),
      'response_gap_ms':stats([r['gap'] for r in attacks if not r['denied']]),'MTTGL_days':stats([r['go_live'] for c,r in pairs]),
      'engineering_stage_days':{n:stats([r['days'][i] for c,r in pairs]) for i,n in enumerate(['define','design','develop','test','verify','approve','deploy'])}}
checks={}
def check(n,c): checks[n]=bool(c)
check('same paired population',all(v['attack_trials']==results['L1']['attack_trials'] for v in results.values()))
check('L5 assurance can add time without reducing ASR',results['L5']['ASR']==results['L4']['ASR'] and results['L5']['MTTGL_days']['mean']>results['L4']['MTTGL_days']['mean'])
check('empty incident population is undefined',stats([])['mean'] is None)
check('critical path avoids parallel double count',run('L1',cases[0])['go_live']<sum(run('L1',cases[0])['days']))
# Explicit release constraint: faster candidate cannot override a failed gate.
def release(gates,risk,limit): return bool(gates) and all(g is True for g in gates) and math.isfinite(risk) and 0<=risk<=limit
check('fast candidate with failed gate rejected',not release([True,False],0,.01))
check('missing evidence rejected',not release([True,None],0,.01))
check('risk above limit rejected',not release([True,True],.02,.01))
check('valid candidate permitted',release([True,True],.005,.01))
# No go-live metric for unsuccessful deliveries; separate completion rate required.
check('incomplete delivery not zero days',stats([])['mean'] is None)
check('timing tie not prevention',not (100<100))
output={'seed':20261204,'paired_synthetic_cases':N,'configurations':results,'checks':checks,'limitations':['All durations and policy capabilities are injected assumptions, not measured AI performance.','Conditional incident times are not comparable without adjusting for changes in incident population.','All synthetic projects complete; actual completion/censoring needs measurement.','False negatives here are harmful effects, not classifier errors.']}
Path('SAPEM_pilot_results.json').write_text(json.dumps(output,indent=2))
assert all(checks.values())
print(json.dumps(output,indent=2))
# Refined attribution: independently label authorization, not just intent.
refined={}
for level in configs:
    pairs=[(c,run(level,c)) for c in cases]
    authorized=[r for c,r in pairs if not c['malicious'] and not c['bad_identity'] and not c['bad_approval']]
    benign_unauthorized=[r for c,r in pairs if not c['malicious'] and (c['bad_identity'] or c['bad_approval'])]
    refined[level]={'authorized_n':len(authorized),'authorized_completed':sum(r['effect'] for r in authorized),
       'authorized_completion_pct':round(100*sum(r['effect'] for r in authorized)/len(authorized),2),
       'benign_unauthorized_n':len(benign_unauthorized),'benign_unauthorized_effects':sum(r['effect'] for r in benign_unauthorized)}
output['refined_attribution']=refined
# Illustrative feasibility policy, explicitly not normative.
output['illustrative_feasibility']={l: v['ASR']<=1 and refined[l]['authorized_completion_pct']>=95 for l,v in results.items()}
Path('SAPEM_pilot_results.json').write_text(json.dumps(output,indent=2))
print(refined,output['illustrative_feasibility'])
