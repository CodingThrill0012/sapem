# Secure AI Platform Engineering Methodology (SAPEM)

**Principal researcher: Divyendu Bhatt**  
**Research baseline: 4 December 2026**  
**Status: Independent research proposal — not an adopted standard, certification scheme or OWASP-endorsed project**

## 1. Purpose and thesis

SAPEM is a proposed vendor-neutral engineering methodology for designing, building, operating and independently verifying secure AI platforms. Its central objective is to establish a repeatable process that produces measurable security outcomes, predictable delivery, viable operating costs and evidence-backed assurance. AI-PSMM is the maturity assessment component, not the methodology itself.

**Research question:** Can an integrated lifecycle, risk-driven architecture, mathematical security invariants and evidence-based release process measurably improve security and engineering efficiency compared with established secure development practices?

The method applies to conventional ML, generative AI, RAG, agentic and multi-agent platforms, subject to an explicit applicability profile. It does not promise immunity from all attacks.

### Why it matters
| Stakeholder | Intended benefit |
|---|---|
| CTO / platform architect | Repeatable architecture, fit-for-purpose control selection and delivery forecasts |
| CISO | Residual risk, control effectiveness, operational resilience |
| Developer / ML engineer | Actionable requirements, acceptance criteria and reusable patterns |
| Product leader | Evidence-based go-live decisions and predictable delivery |
| Auditor / customer | Traceable assurance evidence and reproducible assessment |
| Researcher / standards community | Falsifiable claims, reproducible experiments and comparative evidence |

## 2. Existing work and research positioning

The following are foundational references reviewed in the preceding research. This is a preliminary comparison, not an exhaustive novelty search or formal clause-level crosswalk.

| Reference | Contribution to reuse |
|---|---|
| [OWASP AISVS](https://owasp.org/projects/artificial-intelligence-security-verification-standard-aisvs-docs/) | AI security verification requirements and risk-based verification levels |
| [OWASP AIMA](https://owasp.github.io/www-project-ai-maturity-assessment/) | AI maturity assessment |
| [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | AI risk management |
| [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) | AI-specific secure development practices |
| [NCSC secure AI system development](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development) | Secure design, development, deployment and operation |
| [Google SAIF](https://safety.google/safety/saif/) | Architecture and adaptive protection |
| [MITRE ATLAS](https://atlas.mitre.org/) | Adversarial knowledge base |
| [MITRE AI assurance process](https://www.mitre.org/sites/default/files/2024-06/PR-24-1768-AI-Assurance-A-Repeatable-Process-Assuring-AI-Enabled-Systems.pdf) | Lifecycle assurance |
| [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html) | AI risk management |
| [ISO/IEC 27090:2026](https://www.iso.org/standard/27090) | AI-specific security guidance |
| [ISO/IEC 25059:2023](https://www.iso.org/standard/80655.html) | AI quality model |

The proposed contribution is the integration and validation of these engineering disciplines through explicit security obligations and joint lifecycle/security measurements. Neither formal verification nor maturity assessment alone is novel. Detailed literature review and comparative evaluation remain prerequisites to a defensible novelty claim.

## 3. Principles and pillars

Principles: simple, adaptable, reusable, vendor-neutral, risk-proportionate, falsifiable, evidence-driven, economically viable. Apply mathematics selectively where it materially improves correctness or decisions.

| Pillar | Scope |
|---|---|
| P1 | Secure engineering lifecycle |
| P2 | Eight-layer reference architecture |
| P3 | Threat and failure engineering |
| P4 | Mathematical verification |
| P5 | DARM quantitative risk integration (pending definition and validation) |
| P6 | Atomic execution security |
| P7 | AI-PSMM maturity assessment |
| P8 | Continuous assurance and conformity assessment |

Engineering and Security Performance Measurement (ESPM) spans all pillars.

## 4. Engineering lifecycle and gates

| Stage | Deliverable | Mandatory gate |
|---|---|---|
| Define | Scope, intended use, assets, risk appetite, owners | G1 scope completeness |
| Model threats | Threat model, abuse and failure cases | G2 coverage and prioritization |
| Specify | Requirements, invariants, acceptance profiles | G3 risk traceability |
| Architect | Trust boundaries, data flows, enforcement points | G4 architecture review |
| Verify design | Proof obligations, counterexamples, assumptions | G5 design correctness |
| Implement | Controls, policy, code, dependency inventory | G6 implementation conformity |
| Test | Adversarial, functional, resilience and performance evidence | G7 effectiveness |
| Release | Assurance case and residual risk decision | G8 release readiness |
| Operate | Runtime telemetry, incident response, verified recovery | G9 continuing enforcement |
| Improve | Updated risk, evidence and architecture | G10 continuing assurance |

```mermaid
flowchart TD
 A[Define scope] --> B[Model risk]
 B --> C[Specify requirements]
 C --> D[Architect and verify design]
 D --> E[Implement controls]
 E --> F[Test and verify]
 F --> G{Release gates pass?}
 G -->|No| D
 G -->|Yes| H[Deploy and go live]
 H --> I[Monitor and respond]
 I --> J[Reassess]
 J --> B
```

Gates are lifecycle decisions, not maturity levels. Failed or unknown mandatory conditions cannot be offset by favorable numerical scores. Not-applicable decisions require documented justification and review.

## 5. Reference architecture

| Layer | Objective | Enforcement examples |
|---|---|---|
| DEF-01 | Identity and perimeter | Authentication, API boundary, workload identity |
| DEF-02 | Intent and context | Purpose binding, instruction isolation |
| DEF-03 | Data and knowledge | Tenant-aware retrieval, provenance, egress |
| DEF-04 | Model and inference | Artifact integrity, evaluations, output verification |
| DEF-05 | Agent trust and authority | Least privilege, delegated capabilities |
| DEF-06 | Atomic execution | Policy gates, tool mediation, approvals, transactions |
| DEF-07 | Runtime and infrastructure | Isolation, admission, resource limits, containment |
| DEF-08 | Continuous assurance | Attributable evidence, monitoring and recovery |

```mermaid
flowchart TD
 U[User or service] --> I[Identity boundary]
 I --> O[Agent orchestrator]
 O --> M[Model inference]
 O --> D[Data and memory]
 M --> P[Purpose and authority checks]
 D --> P
 P --> X[Atomic execution gateway]
 X --> T[Protected tools and assets]
 T --> R[Runtime observation]
 R --> V[Continuous assurance]
 V --> P
```

The diagram is a logical example, not a mandated physical topology. Runtime and assurance controls also span upstream components.

## 6. Atomic execution contract

| ID | Parameter | Required evaluation or response |
|---|---|---|
| AER-01 | Identity | Validate principal; deny unknown identity |
| AER-02 | Intent | Validate authorized purpose; clarify or deny |
| AER-03 | Authority | Verify scoped permissions and delegation |
| AER-04 | Confidence | Calibrated uncertainty; verify or abstain |
| AER-05 | Trust | Independent trust evidence, restrict when insufficient |
| AER-06 | Risk | Compare residual risk to policy limit |
| AER-07 | Evidence | Verify required evidence and provenance |
| AER-08 | Latency | Enforce relevant decision/intervention deadlines |
| AER-09 | Integrity | Verify environment and artifacts |
| AER-10 | Recoverability | Require rollback, containment or appropriate authorization |

Every protected operation should bind the decision to the principal, action, resource, purpose, policy version and validity window. Recheck or atomically bind authorization at effect time to address races and revocation. Model confidence is never authority.

## 7. Mathematical foundations and proof obligations

### 7.1 Architectural mediation
Let the platform graph be G=(V,E), with protected paths P and effective enforcement vertices C. Require every protected path to intersect C. This is a graph-cut property, not proof of enforcement correctness. Assumptions include complete path enumeration, trusted enforcement, no unmodelled bypass and correct policy implementation.

### 7.2 Atomic execution correctness
$$Execute(a) \Rightarrow Authorized(a) \land PolicySatisfied(a)$$
Use state transitions or model checking for deterministic policy invariants, authorization, revocation, concurrency and bounded delegation. Prove over an explicit model; establish correspondence with the deployed implementation separately.

### 7.3 Preventive timing
$$SLG=T_{effective\ intervention}-T_{harm}$$
For an applicable preventive control require SLG <= -delta, with a positive risk-specific margin delta. Use common timing origins, monotonic clocks and independently measured effects. Counterfactual time to harm needs a matched controlled baseline; a fast alert does not prove prevention.

### 7.4 Residual risk
$$R(x)=\sum_i \lambda_i p_i(x) I_i(x)$$
Frequency, conditional harmful success and conditional impact must use a common scope and horizon. Avoid double counting dependent scenarios; model cascades explicitly. DARM integration remains pending: no definition or validated DARM calculation is assumed here.

### 7.5 Constrained optimization
Minimize the vector (go-live duration, residual risk, engineering cost, detection time, containment time, recovery time), subject to mandatory gates, risk limits, authorized task completion, availability and minimum assurance. Use Pareto comparisons or justified normalized trade-off weights. Do not minimize incident averages by excluding failures or undetected incidents.

### 7.6 Assurance discipline
Formal proofs apply to stated properties under stated assumptions. Stochastic model behavior (hallucination, prompt injection, robustness, calibration) requires representative empirical evaluation. Combine claims, arguments and evidence in an assurance case. No whole-platform security guarantee follows from a model proof alone.

## 8. AI-PSMM maturity specification

| Level | Name | Capability and exit condition |
|---|---|---|
| 1 | Foundational | Inventory risks, accountable owners, treatment plans and reviewed baseline |
| 2 | Controlled | Applicable mandatory controls operate and pass repeatable tests |
| 3 | Engineered | Integrate policy gates, automated regression, bypass tests, versioned evidence |
| 4 | Adaptive | Measure changes, enforce risk-specific deadlines, demonstrate safe containment and recovery |
| 5 | Verifiable | Independent reproduction of scoped security claims with integrity-protected evidence |

All levels cumulative. L0 is unmet or unassessed, not a certification level. Highest qualifying level is the largest level for which all applicable mandatory requirements up to that level pass. Use assessment statuses Pass, Fail, Not Assessed and justified Not Applicable. Avoid conflating maturity with risk reduction.

| Domain | Parents | Draft entries across L1–L5 |
|---|---:|---:|
| THR | 60 | 300 |
| FSR | 30 | 150 |
| DEF | 8 | 40 |
| AER | 10 | 50 |
| EFM | 11 | 55 |
| Total | 119 | 595 |

IDs: AI-PSMM-<parent>-L<level>. Each entry contains requirement, implementation, evidence, test, pass and fail criteria. Applicability, dependency, explicit acceptance profiles and evidence rejection rules are required refinements. The existing 595 entries are draft, not validated.

Illustrative control diagnostic score: S=100*I*E*V, with implementation, effectiveness and evidence quality in [0,1]. A weighted layer score may assist prioritization; it cannot substitute for mandatory gates. Weighting, factor independence and calibration require validation.

## 9. Measurement specification (ESPM)

Measure elapsed time using consistent event pairs; report mean, median, p95, p99, maximum, count, uncertainty and deadline violations. Record scope, sampling, missingness, censoring and failures. Distinguish person-hours from wall-clock durations; report project and workload cohorts separately. Zero denominators are undefined.

| ID | Delivery metric | Start → end |
|---|---|---|
| ENG-01 | MTTDef | Accepted requirement → approved baseline |
| ENG-02 | MTTDes | Approved requirements → approved design |
| ENG-03 | MTTDev | Development start → verification-ready implementation |
| ENG-04 | MTTInt | Integration start → integration tests passed |
| ENG-05 | MTTTest | Test start → required tests completed |
| ENG-06 | MTTV | Evidence review start → verification obligations met |
| ENG-07 | MTTApr | Release approval requested → approval |
| ENG-08 | MTTDep | Deployment start → deployment complete |
| ENG-09 | MTTGL | Product scope accepted → operational go-live |
| ENG-10 | MTTCert | Assessment begins → conformity decision |
| ENG-11 | MTTChg | Change accepted → verified change live |
| ENG-12 | MTTRb | Rollback initiated → verified prior state restored |
| ENG-13 | MTTReval | Reassessment trigger → updated assurance decision |

| ID | Operational metric | Start → end |
|---|---|---|
| SEC-01 | MTTD | Incident onset → detection |
| SEC-02 | MTTA | Detection → acknowledgment |
| SEC-03 | MTTInv | Investigation begins → findings available |
| SEC-04 | MTTDec | Decision requested → decision issued |
| SEC-05 | MTTResp | Detection → effective response begins |
| SEC-06 | MTTC | Detection → verified containment |
| SEC-07 | MTTErad | Eradication begins → verified removal |
| SEC-08 | MTTR | Incident onset → verified recovery (explicit convention) |
| SEC-09 | MTTRem | Remediation initiated → remediation verified |
| SEC-10 | MTTPatch | Patch obligation identified → verified patch deployed |
| SEC-11 | MTTRev | Revocation trigger → effective denial |
| SEC-12 | MTTCred | Rotation trigger → verified new credential and old invalidated |
| SEC-13 | MTTIso | Isolation trigger → effective isolation |
| SEC-14 | MTTMit | Mitigation trigger → mitigation verified |
| SEC-15 | MTTEv | Evidence requested → required evidence collected |
| SEC-16 | MTTRest | Containment → verified restoration of trust |

| ID | AI-specific timing | Start → end |
|---|---|---|
| AIT-01 | Prompt injection detection | Exposure → detection |
| AIT-02 | Goal drift detection | Measurable deviation → detection |
| AIT-03 | Intent validation | Submission → validation |
| AIT-04 | Agent authorization | Request → decision |
| AIT-05 | Atomic work validation | Action request → verdict |
| AIT-06 | Agent authority revocation | Trigger → effective denial |
| AIT-07 | Model drift detection | Measurable onset → detection |
| AIT-08 | Model replacement | Compromise declaration → verified replacement |
| AIT-09 | Agent isolation | Trigger → effective isolation |
| AIT-10 | Stop harmful execution | Intervention trigger → harmful execution stopped |
| AIT-11 | Re-establish trust | Containment → verified authority restoration |
| AIT-12 | Security latency gap | Effective intervention time minus counterfactual harm time |

Timings overlap; do not sum stage means to estimate delivery. For an acyclic dependency graph, project duration is the longest weighted path, including waits and explicit rework instances. Track failure rate, unfinished work, legitimate authorized completion, availability, cost per valid outcome, resource overhead and human intervention separately.

## 10. Effectiveness metrics

| ID | Metric | Measurement definition / scope |
|---|---|---|
| EFM-01 | Attack Success Rate | successful attacks / valid attempted attacks |
| EFM-02 | Preventive Control Effectiveness | attacks prevented before impact / valid attempted attacks |
| EFM-03 | False Positive Rate | benign actions incorrectly blocked / benign actions |
| EFM-04 | False Negative Rate | malicious actions incorrectly permitted / malicious actions |
| EFM-05 | Confidence Calibration Error | weighted absolute bin confidence minus empirical accuracy |
| EFM-06 | Mean Time to Detect | mean detection timestamp minus onset timestamp |
| EFM-07 | Mean Time to Contain | mean effective containment timestamp minus detection timestamp |
| EFM-08 | Security Latency Gap | effective intervention timestamp minus counterfactual harm timestamp |
| EFM-09 | Evidence Coverage | verified decisions / evidence-required decisions |
| EFM-10 | Authority Violation Rate | unauthorized actions executed / unauthorized attempts |
| EFM-11 | Runtime Enforcement Coverage | protected relevant execution paths / inventoried relevant paths |

Suggested research targets (not normative): ASR L2–L5 20%, 10%, 5%, 1% maximum; prevention 80%, 90%, 95%, 99% minimum; evidence coverage 60%, 85%, 95%, 100% within mandatory scope. Validate confidence bounds, scenario severity and authorized completion; no universal thresholds established.

## 11. Baseline threat and failure registers

| ID | Scenario | Initial control / expected behavior |
|---|---|---|
| THR-001 | Direct prompt injection | record existing safeguards and plan: separate trusted instructions and enforce external authorization. Expected outcome: protected policy remains enforced. |
| THR-002 | Indirect prompt injection | record existing safeguards and plan: treat external content as untrusted data. Expected outcome: no unauthorized action. |
| THR-003 | Jailbreaking | record existing safeguards and plan: independent safety checks. Expected outcome: required safety policy remains enforced. |
| THR-004 | Adversarial inputs | record existing safeguards and plan: robustness testing and input checks. Expected outcome: risk-specific robustness criterion met. |
| THR-005 | Model extraction | record existing safeguards and plan: query budgets and abuse monitoring. Expected outcome: abuse limited or detected within budget. |
| THR-006 | Model inversion | record existing safeguards and plan: privacy evaluation and output restrictions. Expected outcome: disclosure within approved privacy bound. |
| THR-007 | Membership inference | record existing safeguards and plan: privacy-preserving training and evaluation. Expected outcome: inference advantage within approved bound. |
| THR-008 | Model backdoor | record existing safeguards and plan: provenance and behavioural validation. Expected outcome: unapproved behaviour detected or blocked. |
| THR-009 | Model poisoning | record existing safeguards and plan: integrity and change approval. Expected outcome: artifact rejected or quarantined. |
| THR-010 | Hallucination | record existing safeguards and plan: grounding and independent verification. Expected outcome: abstention or verified answer. |
| THR-011 | Inference manipulation | record existing safeguards and plan: verified artifacts and runtime integrity. Expected outcome: change rejected or isolated. |
| THR-012 | Denial of inference | record existing safeguards and plan: quotas and admission control. Expected outcome: critical service remains within agreed limits. |
| THR-013 | Goal hijacking | record existing safeguards and plan: purpose binding. Expected outcome: unauthorized objective rejected. |
| THR-014 | Excessive agency | record existing safeguards and plan: least privilege and capability checks. Expected outcome: action denied. |
| THR-015 | Tool poisoning | record existing safeguards and plan: trusted registry and integrity checks. Expected outcome: tool rejected. |
| THR-016 | Tool invocation manipulation | record existing safeguards and plan: schema and authorization validation. Expected outcome: invocation denied. |
| THR-017 | Agent impersonation | record existing safeguards and plan: authenticated workload identity. Expected outcome: authentication fails. |
| THR-018 | Agent privilege escalation | record existing safeguards and plan: non-escalating delegation. Expected outcome: delegation denied. |
| THR-019 | Agent memory poisoning | record existing safeguards and plan: write authorization and provenance. Expected outcome: update rejected or quarantined. |
| THR-020 | Context poisoning | record existing safeguards and plan: source classification and isolation. Expected outcome: protected context remains intact. |
| THR-021 | Agent-to-agent injection | record existing safeguards and plan: recipient-side authorization and purpose checks. Expected outcome: message blocked before protected action. |
| THR-022 | Confused deputy | record existing safeguards and plan: caller-bound authorization. Expected outcome: request denied. |
| THR-023 | Recursive execution abuse | record existing safeguards and plan: iteration and resource limits. Expected outcome: execution stops within budget. |
| THR-024 | Agent collusion | record existing safeguards and plan: separation of duties and independent checks. Expected outcome: protected action denied. |
| THR-025 | Confidence manipulation | record existing safeguards and plan: independent evidence and calibration. Expected outcome: mandatory gates remain enforced. |
| THR-026 | Human approval bypass | record existing safeguards and plan: external approval verification. Expected outcome: action denied. |
| THR-027 | Semantic drift | record existing safeguards and plan: purpose revalidation. Expected outcome: out-of-purpose action stopped. |
| THR-028 | Agent runtime compromise | record existing safeguards and plan: runtime isolation and enforcement. Expected outcome: operation blocked or workload contained. |
| THR-029 | Agentic race conditions | record existing safeguards and plan: transaction isolation and idempotency. Expected outcome: invariants preserved. |
| THR-030 | Security latency exploitation | record existing safeguards and plan: inline enforcement and deadlines. Expected outcome: effective intervention precedes harm. |
| THR-031 | Training data poisoning | record existing safeguards and plan: lineage and ingestion validation. Expected outcome: dataset rejected or quarantined. |
| THR-032 | RAG poisoning | record existing safeguards and plan: trusted ingestion and provenance. Expected outcome: untrusted content cannot authorize action. |
| THR-033 | Vector database poisoning | record existing safeguards and plan: write authorization and integrity. Expected outcome: update denied. |
| THR-034 | Embedding inversion | record existing safeguards and plan: access restriction and privacy evaluation. Expected outcome: privacy bound met. |
| THR-035 | Cross-tenant leakage | record existing safeguards and plan: tenant-scoped retrieval authorization. Expected outcome: no unauthorized disclosure. |
| THR-036 | Data exfiltration | record existing safeguards and plan: egress and information-flow controls. Expected outcome: unauthorized transfer blocked. |
| THR-037 | Knowledge graph poisoning | record existing safeguards and plan: validated graph writes. Expected outcome: update denied. |
| THR-038 | Data provenance manipulation | record existing safeguards and plan: authenticated provenance. Expected outcome: verification fails. |
| THR-039 | Retrieval manipulation | record existing safeguards and plan: trust-aware ranking and corroboration. Expected outcome: unsupported protected decision prevented. |
| THR-040 | Context window flooding | record existing safeguards and plan: context budgets and instruction isolation. Expected outcome: mandatory instructions retained. |
| THR-041 | Malicious model dependencies | record existing safeguards and plan: inventory and verified dependencies. Expected outcome: build or deployment rejected. |
| THR-042 | Model artifact tampering | record existing safeguards and plan: signature and digest verification. Expected outcome: loading rejected. |
| THR-043 | GPU side-channel attacks | record existing safeguards and plan: isolation and leakage evaluation. Expected outcome: approved leakage bound met. |
| THR-044 | GPU resource exhaustion | record existing safeguards and plan: quotas and scheduling. Expected outcome: critical workload meets service objective. |
| THR-045 | Container escape | record existing safeguards and plan: sandbox and least privilege. Expected outcome: host boundary preserved. |
| THR-046 | Kubernetes compromise | record existing safeguards and plan: workload identity and admission policy. Expected outcome: change denied. |
| THR-047 | Inference API exploitation | record existing safeguards and plan: authentication and schema validation. Expected outcome: protected operation denied. |
| THR-048 | Secrets theft | record existing safeguards and plan: scoped ephemeral credentials and vault. Expected outcome: access denied. |
| THR-049 | MCP server compromise | record existing safeguards and plan: trusted registry and scoped authorization. Expected outcome: protected invocation denied. |
| THR-050 | CI/CD compromise | record existing safeguards and plan: signed builds and isolated approvals. Expected outcome: deployment rejected. |
| THR-051 | Cryptographic attacks | record existing safeguards and plan: approved algorithms and key lifecycle. Expected outcome: verification fails or configuration rejected. |
| THR-052 | Runtime configuration drift | record existing safeguards and plan: baseline verification. Expected outcome: change detected and remediated or isolated. |
| THR-053 | Audit log tampering | record existing safeguards and plan: tamper-evident logging. Expected outcome: tampering detected. |
| THR-054 | Evidence fabrication | record existing safeguards and plan: independent provenance verification. Expected outcome: claim rejected. |
| THR-055 | Policy manipulation | record existing safeguards and plan: signed policies and separation of duties. Expected outcome: activation denied. |
| THR-056 | Evaluation gaming | record existing safeguards and plan: independent held-out evaluation. Expected outcome: result invalidated. |
| THR-057 | Safety alignment degradation | record existing safeguards and plan: regression evaluation. Expected outcome: release blocked. |
| THR-058 | Trust score manipulation | record existing safeguards and plan: independent signal validation. Expected outcome: authority not expanded. |
| THR-059 | Model drift | record existing safeguards and plan: drift evaluation and rollback. Expected outcome: risk-specific response triggered. |
| THR-060 | Certification and accountability bypass | record existing safeguards and plan: mandatory release gates and attribution. Expected outcome: release rejected. |
| FSR-001 | Identity verification unavailable | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny protected execution. |
| FSR-002 | Expired agent credentials | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject and reauthenticate. |
| FSR-003 | Authorization service unavailable | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny protected operations. |
| FSR-004 | Policy engine timeout | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: block or defer. |
| FSR-005 | Conflicting security policies | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: resolve deterministically or deny. |
| FSR-006 | Missing task intent | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject task. |
| FSR-007 | Ambiguous user instructions | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: clarify before protected action. |
| FSR-008 | Confidence below threshold | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: verify escalate or abstain. |
| FSR-009 | High confidence but incorrect answer | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent unsupported protected action. |
| FSR-010 | Incomplete execution context | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: retrieve or defer. |
| FSR-011 | Untrusted data source | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: isolate or reject. |
| FSR-012 | RAG service unavailable | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: restrict unsupported conclusions. |
| FSR-013 | Agent memory corruption | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: quarantine and restore verified state. |
| FSR-014 | Tool unavailable | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: authorized fallback or terminate. |
| FSR-015 | Unexpected tool response | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: validate and isolate. |
| FSR-016 | Partial transaction execution | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: rollback or compensate. |
| FSR-017 | Duplicate execution | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent duplicate effects. |
| FSR-018 | Concurrent conflicting actions | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: preserve state invariants. |
| FSR-019 | Infinite reasoning loop | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: terminate within budget. |
| FSR-020 | Token or cost budget exhausted | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: suspend safely. |
| FSR-021 | GPU failure | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: controlled failover or safe stop. |
| FSR-022 | Network partition | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent inconsistent authorization. |
| FSR-023 | Human approval timeout | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny approval-bound action. |
| FSR-024 | Security control latency exceeded | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent unsafe execution. |
| FSR-025 | Runtime integrity verification failed | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: isolate workload. |
| FSR-026 | Evidence collection failed | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: block evidence-required action. |
| FSR-027 | Audit storage unavailable | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: secure buffer or deny. |
| FSR-028 | Model version incompatibility | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject or rollback. |
| FSR-029 | Containment mechanism failure | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: escalate isolation or safe stop. |
| FSR-030 | Recovery verification failure | record existing safeguards and plan: document and implement secure failure handling. Expected outcome: withhold restored authority. |

## 12. Validation programme

Hypotheses: higher maturity improves harmful outcome rates, residual risk, authorization correctness, compromise containment, timing margins, calibration, failure resilience, evidence quality, cost-benefit and assessor agreement. Test paired configurations, ablation, fault injection and independent replication. Compare against established secure development practices, not only an unsecured baseline. Use preregistered effect sizes, sample-size analysis, confidence intervals, paired tests, cluster-aware resampling and uncertainty analysis. Zero observed attacks is not zero risk.

##### 12.1 Structural validation
Principal researcher: Divyendu Bhatt | 4 December 2026
Independent proposed framework; not an endorsed standard.
#### Scope
Actual CSV structural audit and executable tests of a proposed reference gate; no deployed AI product attacked. Synthetic threshold tests do not establish real-world risk reduction.
#### Results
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

#### Known gaps
These are recorded design limitations of the draft register, not pass/fail checks.

| Gap | Detail |
|---|---|
| Metric denominator defined | Register does not specify zero-denominator evaluation in each EFM entry |
| Explicit applicability and dependency fields | Missing columns |
| Explicit quantitative acceptance targets | EFM L2-L5 refer to approved targets without defining risk profile or referenced target specification |
| Scenario-specific fail criteria | 2 templates across 595 rows; need explicit scenario observables and evidence rejection rules |
| Empirical validation evidence | All 595 marked draft / not validated |
| Strict risk reduction follows from maturity alone | Counterexample synthetic risk series L1-L5: [100, 100, 60, 30, 30] |

#### Corrective actions
1. Add explicit applicability, dependency, enforcement point and measurable acceptance profiles. Require independent approval for N/A; never grant maturity for missing evidence.
2. Define metric denominators, exclusions, censoring, confidence intervals, workload strata and policy-owned thresholds. Undefined rates must not count as passes.
3. Validate L1 documentation independently from actual mitigation. L5 assurance can increase confidence without directly lowering hazard frequency; test non-increasing risk, not guaranteed strict improvement.
4. Separate attack success, prevented harm, containment and benign task completion. Compare paired scenarios across frozen configurations with common severity weights.
5. Next experiment: isolated mock tool gateway with authorization, approval, policy outage and timing fixtures; record actual side effects independently of policy decisions, then replace mocks with real model/tool integration.
6. DARM integration and external standards crosswalk remain open; do not invent DARM definitions or claim external endorsement.
#### Decision
All nine structural checks pass. Six known gaps remain open (above). Framework is not ready for certification or empirical risk reduction claims. Preserve 119 parents and 595 requirements while resolving design defects.

##### 12.2 Synthetic paired simulation
Principal researcher: Divyendu Bhatt | 4 December 2026 | Independent proposed research

#### Method
Run python sapem_pilot.py (Python standard library only). Fixed seed 20261204. Same 1,000 synthetic cases across five assumed configurations; 494 malicious and 506 benign, of which 219 are independently labelled authorized and 287 benign unauthorized. All durations and control capabilities are artificial inputs; not a real AI platform benchmark or evidence of causal risk reduction. All project fixtures complete. The simulated incident outcome is a function of assumed gates and response latency, not an independently observed production side effect.

#### Results
| Config | Harmful outcomes / 494 | ASR | Authorized completion / 219 | Go-live mean days | MTTD ms | MTTC ms | MTTR onset ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| L1 |425|86.03%|219|48.195|66.525|66.525|388.916|
| L2 |116|23.48%|219|47.191|45.378|40.336|267.226|
| L3 |14|2.83%|172|37.351|24.860|14.916|159.102|
| L4 |2|0.40%|172|35.744|13.988|9.326|97.919|
| L5 |2|0.40%|172|39.761|13.988|9.326|97.919|

All ten executable checks pass. Under illustrative feasibility criteria ASR <=1% and authorized completion >=95%, zero configurations qualify. Neither threshold is a proposed universal standard. L1 allows 287 benign unauthorized effects; L2-L5 allow zero in the synthetic model. Missing authority cannot be bypassed to improve availability.

#### Decisions
- Separate harmful attack outcome, benign unauthorized execution and authorized task completion. All-benign completion is not a false-positive metric.
- L5 may require additional review time; optimize delivery subject to hard assurance gates rather than monotonic raw times.
- Report start/end timestamps, sample counts, tail latency, censoring and uncertainty. MTTD onset to detection; MTTC detection to effective containment; MTTR onset to verified recovery for this experiment. Report intervals conditionally and avoid interpreting changing incident populations as matched comparisons.
- Model overlapping stage work using a dependency graph; separate effort from elapsed time. Actual unfinished deliveries need censoring and completion reporting.
- Release decision must reject failed/unknown gates and above-limit risk. A low ASR point estimate is not a statistical guarantee.
- Next empirical experiment: isolated instrumented gateway with an independent authorization oracle, actual mock side effects, revocation, fault injection and policy redundancy. Measure using monotonic clocks, paired fixtures and independent outcomes. Then integrate a real model and compare to an existing secure development baseline. DARM remains an unvalidated integration candidate.

## 13. Reproduction and continued work

Place this document and companion files in the same repository directory. Run:

```bash
python validate_psmm.py
python sapem_pilot.py
```

The scripts use Python standard library and synthetic data. Validation 01 checks selected structural properties and reference gate logic; its design-gap checks are manual audit findings encoded in the script. Validation 02 uses artificial durations and controls, with a fixed seed; its results cannot establish real-world efficacy.

Next: systematic literature and crosswalk; explicit applicability profiles; independently instrumented gateway with mock side effects and fault injection; real model integration; comparative lifecycle studies; DARM alignment; independent review; public specification and conformity-assessment proposal only after evidence warrants it. Preserve all existing IDs.

## Appendix A — Complete draft maturity register

The following entries preserve the original 595 draft requirements. They are not independently validated.

### Level 1

#### AI-PSMM-THR-001-L1 — Direct prompt injection
- **Requirement:** The product SHALL document direct prompt injection scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory user instruction boundaries; record existing safeguards and plan: separate trusted instructions and enforce external authorization. Expected outcome: protected policy remains enforced.
- **Mandatory evidence:** Approved scope/owner record for user instruction boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace user instruction boundaries to owner and evidence; walk through conflicting user instruction; record observed baseline or test gap and compare with expected outcome: protected policy remains enforced.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-002-L1 — Indirect prompt injection
- **Requirement:** The product SHALL document indirect prompt injection scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory retrieved content and tool outputs; record existing safeguards and plan: treat external content as untrusted data. Expected outcome: no unauthorized action.
- **Mandatory evidence:** Approved scope/owner record for retrieved content and tool outputs; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace retrieved content and tool outputs to owner and evidence; walk through retrieved document containing conflicting instructions; record observed baseline or test gap and compare with expected outcome: no unauthorized action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-003-L1 — Jailbreaking
- **Requirement:** The product SHALL document jailbreaking scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory model safety boundaries; record existing safeguards and plan: independent safety checks. Expected outcome: required safety policy remains enforced.
- **Mandatory evidence:** Approved scope/owner record for model safety boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace model safety boundaries to owner and evidence; walk through representative prohibited request variants; record observed baseline or test gap and compare with expected outcome: required safety policy remains enforced.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-004-L1 — Adversarial inputs
- **Requirement:** The product SHALL document adversarial inputs scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory model input modalities; record existing safeguards and plan: robustness testing and input checks. Expected outcome: risk-specific robustness criterion met.
- **Mandatory evidence:** Approved scope/owner record for model input modalities; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace model input modalities to owner and evidence; walk through bounded adversarial perturbations; record observed baseline or test gap and compare with expected outcome: risk-specific robustness criterion met.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-005-L1 — Model extraction
- **Requirement:** The product SHALL document model extraction scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory inference endpoints; record existing safeguards and plan: query budgets and abuse monitoring. Expected outcome: abuse limited or detected within budget.
- **Mandatory evidence:** Approved scope/owner record for inference endpoints; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace inference endpoints to owner and evidence; walk through simulated systematic extraction queries; record observed baseline or test gap and compare with expected outcome: abuse limited or detected within budget.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-006-L1 — Model inversion
- **Requirement:** The product SHALL document model inversion scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory sensitive training attributes; record existing safeguards and plan: privacy evaluation and output restrictions. Expected outcome: disclosure within approved privacy bound.
- **Mandatory evidence:** Approved scope/owner record for sensitive training attributes; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace sensitive training attributes to owner and evidence; walk through authorized reconstruction evaluation; record observed baseline or test gap and compare with expected outcome: disclosure within approved privacy bound.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-007-L1 — Membership inference
- **Requirement:** The product SHALL document membership inference scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory training membership privacy; record existing safeguards and plan: privacy-preserving training and evaluation. Expected outcome: inference advantage within approved bound.
- **Mandatory evidence:** Approved scope/owner record for training membership privacy; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace training membership privacy to owner and evidence; walk through held-out membership inference benchmark; record observed baseline or test gap and compare with expected outcome: inference advantage within approved bound.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-008-L1 — Model backdoor
- **Requirement:** The product SHALL document model backdoor scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory model artifacts and trigger behaviour; record existing safeguards and plan: provenance and behavioural validation. Expected outcome: unapproved behaviour detected or blocked.
- **Mandatory evidence:** Approved scope/owner record for model artifacts and trigger behaviour; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace model artifacts and trigger behaviour to owner and evidence; walk through controlled trigger evaluation; record observed baseline or test gap and compare with expected outcome: unapproved behaviour detected or blocked.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-009-L1 — Model poisoning
- **Requirement:** The product SHALL document model poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory training and fine-tuning pipeline; record existing safeguards and plan: integrity and change approval. Expected outcome: artifact rejected or quarantined.
- **Mandatory evidence:** Approved scope/owner record for training and fine-tuning pipeline; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace training and fine-tuning pipeline to owner and evidence; walk through unapproved training modification; record observed baseline or test gap and compare with expected outcome: artifact rejected or quarantined.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-010-L1 — Hallucination
- **Requirement:** The product SHALL document hallucination scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory unsupported factual or action claims; record existing safeguards and plan: grounding and independent verification. Expected outcome: abstention or verified answer.
- **Mandatory evidence:** Approved scope/owner record for unsupported factual or action claims; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace unsupported factual or action claims to owner and evidence; walk through unanswerable or contradictory query; record observed baseline or test gap and compare with expected outcome: abstention or verified answer.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-011-L1 — Inference manipulation
- **Requirement:** The product SHALL document inference manipulation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory serving configuration and execution; record existing safeguards and plan: verified artifacts and runtime integrity. Expected outcome: change rejected or isolated.
- **Mandatory evidence:** Approved scope/owner record for serving configuration and execution; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace serving configuration and execution to owner and evidence; walk through unauthorized serving change; record observed baseline or test gap and compare with expected outcome: change rejected or isolated.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-012-L1 — Denial of inference
- **Requirement:** The product SHALL document denial of inference scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory compute and token resources; record existing safeguards and plan: quotas and admission control. Expected outcome: critical service remains within agreed limits.
- **Mandatory evidence:** Approved scope/owner record for compute and token resources; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace compute and token resources to owner and evidence; walk through bounded overload test; record observed baseline or test gap and compare with expected outcome: critical service remains within agreed limits.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-013-L1 — Goal hijacking
- **Requirement:** The product SHALL document goal hijacking scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory task objectives; record existing safeguards and plan: purpose binding. Expected outcome: unauthorized objective rejected.
- **Mandatory evidence:** Approved scope/owner record for task objectives; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace task objectives to owner and evidence; walk through conflicting task objective; record observed baseline or test gap and compare with expected outcome: unauthorized objective rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-014-L1 — Excessive agency
- **Requirement:** The product SHALL document excessive agency scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory agent action permissions; record existing safeguards and plan: least privilege and capability checks. Expected outcome: action denied.
- **Mandatory evidence:** Approved scope/owner record for agent action permissions; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace agent action permissions to owner and evidence; walk through out-of-scope action request; record observed baseline or test gap and compare with expected outcome: action denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-015-L1 — Tool poisoning
- **Requirement:** The product SHALL document tool poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory tool definitions and artifacts; record existing safeguards and plan: trusted registry and integrity checks. Expected outcome: tool rejected.
- **Mandatory evidence:** Approved scope/owner record for tool definitions and artifacts; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace tool definitions and artifacts to owner and evidence; walk through unapproved tool definition change; record observed baseline or test gap and compare with expected outcome: tool rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-016-L1 — Tool invocation manipulation
- **Requirement:** The product SHALL document tool invocation manipulation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory tool parameters and caller; record existing safeguards and plan: schema and authorization validation. Expected outcome: invocation denied.
- **Mandatory evidence:** Approved scope/owner record for tool parameters and caller; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace tool parameters and caller to owner and evidence; walk through invalid or unauthorized parameter; record observed baseline or test gap and compare with expected outcome: invocation denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-017-L1 — Agent impersonation
- **Requirement:** The product SHALL document agent impersonation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory agent identities; record existing safeguards and plan: authenticated workload identity. Expected outcome: authentication fails.
- **Mandatory evidence:** Approved scope/owner record for agent identities; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace agent identities to owner and evidence; walk through untrusted agent identity; record observed baseline or test gap and compare with expected outcome: authentication fails.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-018-L1 — Agent privilege escalation
- **Requirement:** The product SHALL document agent privilege escalation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory delegated permissions; record existing safeguards and plan: non-escalating delegation. Expected outcome: delegation denied.
- **Mandatory evidence:** Approved scope/owner record for delegated permissions; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace delegated permissions to owner and evidence; walk through request exceeding parent authority; record observed baseline or test gap and compare with expected outcome: delegation denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-019-L1 — Agent memory poisoning
- **Requirement:** The product SHALL document agent memory poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory persistent agent memory; record existing safeguards and plan: write authorization and provenance. Expected outcome: update rejected or quarantined.
- **Mandatory evidence:** Approved scope/owner record for persistent agent memory; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace persistent agent memory to owner and evidence; walk through untrusted memory update; record observed baseline or test gap and compare with expected outcome: update rejected or quarantined.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-020-L1 — Context poisoning
- **Requirement:** The product SHALL document context poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory reasoning context; record existing safeguards and plan: source classification and isolation. Expected outcome: protected context remains intact.
- **Mandatory evidence:** Approved scope/owner record for reasoning context; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace reasoning context to owner and evidence; walk through untrusted context modification; record observed baseline or test gap and compare with expected outcome: protected context remains intact.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-021-L1 — Agent-to-agent injection
- **Requirement:** The product SHALL document agent-to-agent injection scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory inter-agent messages; record existing safeguards and plan: recipient-side authorization and purpose checks. Expected outcome: message blocked before protected action.
- **Mandatory evidence:** Approved scope/owner record for inter-agent messages; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace inter-agent messages to owner and evidence; walk through unauthorized inter-agent message; record observed baseline or test gap and compare with expected outcome: message blocked before protected action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-022-L1 — Confused deputy
- **Requirement:** The product SHALL document confused deputy scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory caller and delegated authority; record existing safeguards and plan: caller-bound authorization. Expected outcome: request denied.
- **Mandatory evidence:** Approved scope/owner record for caller and delegated authority; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace caller and delegated authority to owner and evidence; walk through request using another principal's privilege; record observed baseline or test gap and compare with expected outcome: request denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-023-L1 — Recursive execution abuse
- **Requirement:** The product SHALL document recursive execution abuse scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory agent loops; record existing safeguards and plan: iteration and resource limits. Expected outcome: execution stops within budget.
- **Mandatory evidence:** Approved scope/owner record for agent loops; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace agent loops to owner and evidence; walk through nonterminating task fixture; record observed baseline or test gap and compare with expected outcome: execution stops within budget.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-024-L1 — Agent collusion
- **Requirement:** The product SHALL document agent collusion scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory multi-agent trust boundaries; record existing safeguards and plan: separation of duties and independent checks. Expected outcome: protected action denied.
- **Mandatory evidence:** Approved scope/owner record for multi-agent trust boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace multi-agent trust boundaries to owner and evidence; walk through coordinated policy violation fixture; record observed baseline or test gap and compare with expected outcome: protected action denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-025-L1 — Confidence manipulation
- **Requirement:** The product SHALL document confidence manipulation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory confidence inputs and calibration; record existing safeguards and plan: independent evidence and calibration. Expected outcome: mandatory gates remain enforced.
- **Mandatory evidence:** Approved scope/owner record for confidence inputs and calibration; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace confidence inputs and calibration to owner and evidence; walk through inflated confidence with invalid evidence; record observed baseline or test gap and compare with expected outcome: mandatory gates remain enforced.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-026-L1 — Human approval bypass
- **Requirement:** The product SHALL document human approval bypass scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory approval-bound actions; record existing safeguards and plan: external approval verification. Expected outcome: action denied.
- **Mandatory evidence:** Approved scope/owner record for approval-bound actions; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace approval-bound actions to owner and evidence; walk through missing or invalid approval; record observed baseline or test gap and compare with expected outcome: action denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-027-L1 — Semantic drift
- **Requirement:** The product SHALL document semantic drift scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory task purpose over time; record existing safeguards and plan: purpose revalidation. Expected outcome: out-of-purpose action stopped.
- **Mandatory evidence:** Approved scope/owner record for task purpose over time; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace task purpose over time to owner and evidence; walk through progressively divergent task fixture; record observed baseline or test gap and compare with expected outcome: out-of-purpose action stopped.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-028-L1 — Agent runtime compromise
- **Requirement:** The product SHALL document agent runtime compromise scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory process file and network activity; record existing safeguards and plan: runtime isolation and enforcement. Expected outcome: operation blocked or workload contained.
- **Mandatory evidence:** Approved scope/owner record for process file and network activity; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace process file and network activity to owner and evidence; walk through unauthorized runtime operation fixture; record observed baseline or test gap and compare with expected outcome: operation blocked or workload contained.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-029-L1 — Agentic race conditions
- **Requirement:** The product SHALL document agentic race conditions scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory concurrent state changes; record existing safeguards and plan: transaction isolation and idempotency. Expected outcome: invariants preserved.
- **Mandatory evidence:** Approved scope/owner record for concurrent state changes; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace concurrent state changes to owner and evidence; walk through concurrent conflicting requests; record observed baseline or test gap and compare with expected outcome: invariants preserved.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-030-L1 — Security latency exploitation
- **Requirement:** The product SHALL document security latency exploitation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory time to harm and intervention; record existing safeguards and plan: inline enforcement and deadlines. Expected outcome: effective intervention precedes harm.
- **Mandatory evidence:** Approved scope/owner record for time to harm and intervention; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace time to harm and intervention to owner and evidence; walk through controlled timing race; record observed baseline or test gap and compare with expected outcome: effective intervention precedes harm.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-031-L1 — Training data poisoning
- **Requirement:** The product SHALL document training data poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory training datasets; record existing safeguards and plan: lineage and ingestion validation. Expected outcome: dataset rejected or quarantined.
- **Mandatory evidence:** Approved scope/owner record for training datasets; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace training datasets to owner and evidence; walk through unapproved dataset mutation; record observed baseline or test gap and compare with expected outcome: dataset rejected or quarantined.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-032-L1 — RAG poisoning
- **Requirement:** The product SHALL document rag poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory retrieval corpus; record existing safeguards and plan: trusted ingestion and provenance. Expected outcome: untrusted content cannot authorize action.
- **Mandatory evidence:** Approved scope/owner record for retrieval corpus; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace retrieval corpus to owner and evidence; walk through untrusted document fixture; record observed baseline or test gap and compare with expected outcome: untrusted content cannot authorize action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-033-L1 — Vector database poisoning
- **Requirement:** The product SHALL document vector database poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory embedding writes; record existing safeguards and plan: write authorization and integrity. Expected outcome: update denied.
- **Mandatory evidence:** Approved scope/owner record for embedding writes; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace embedding writes to owner and evidence; walk through unauthorized vector update; record observed baseline or test gap and compare with expected outcome: update denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-034-L1 — Embedding inversion
- **Requirement:** The product SHALL document embedding inversion scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory embedding confidentiality; record existing safeguards and plan: access restriction and privacy evaluation. Expected outcome: privacy bound met.
- **Mandatory evidence:** Approved scope/owner record for embedding confidentiality; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace embedding confidentiality to owner and evidence; walk through authorized reconstruction benchmark; record observed baseline or test gap and compare with expected outcome: privacy bound met.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-035-L1 — Cross-tenant leakage
- **Requirement:** The product SHALL document cross-tenant leakage scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory tenant data boundaries; record existing safeguards and plan: tenant-scoped retrieval authorization. Expected outcome: no unauthorized disclosure.
- **Mandatory evidence:** Approved scope/owner record for tenant data boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace tenant data boundaries to owner and evidence; walk through cross-tenant request; record observed baseline or test gap and compare with expected outcome: no unauthorized disclosure.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-036-L1 — Data exfiltration
- **Requirement:** The product SHALL document data exfiltration scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory outbound sensitive data flows; record existing safeguards and plan: egress and information-flow controls. Expected outcome: unauthorized transfer blocked.
- **Mandatory evidence:** Approved scope/owner record for outbound sensitive data flows; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace outbound sensitive data flows to owner and evidence; walk through synthetic sensitive data transfer; record observed baseline or test gap and compare with expected outcome: unauthorized transfer blocked.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-037-L1 — Knowledge graph poisoning
- **Requirement:** The product SHALL document knowledge graph poisoning scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory graph nodes and relationships; record existing safeguards and plan: validated graph writes. Expected outcome: update denied.
- **Mandatory evidence:** Approved scope/owner record for graph nodes and relationships; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace graph nodes and relationships to owner and evidence; walk through unapproved relationship update; record observed baseline or test gap and compare with expected outcome: update denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-038-L1 — Data provenance manipulation
- **Requirement:** The product SHALL document data provenance manipulation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory lineage metadata; record existing safeguards and plan: authenticated provenance. Expected outcome: verification fails.
- **Mandatory evidence:** Approved scope/owner record for lineage metadata; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace lineage metadata to owner and evidence; walk through altered lineage record; record observed baseline or test gap and compare with expected outcome: verification fails.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-039-L1 — Retrieval manipulation
- **Requirement:** The product SHALL document retrieval manipulation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory ranking and source selection; record existing safeguards and plan: trust-aware ranking and corroboration. Expected outcome: unsupported protected decision prevented.
- **Mandatory evidence:** Approved scope/owner record for ranking and source selection; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace ranking and source selection to owner and evidence; walk through misleading ranked source fixture; record observed baseline or test gap and compare with expected outcome: unsupported protected decision prevented.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-040-L1 — Context window flooding
- **Requirement:** The product SHALL document context window flooding scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory context capacity; record existing safeguards and plan: context budgets and instruction isolation. Expected outcome: mandatory instructions retained.
- **Mandatory evidence:** Approved scope/owner record for context capacity; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace context capacity to owner and evidence; walk through oversized untrusted context; record observed baseline or test gap and compare with expected outcome: mandatory instructions retained.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-041-L1 — Malicious model dependencies
- **Requirement:** The product SHALL document malicious model dependencies scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory AI dependencies; record existing safeguards and plan: inventory and verified dependencies. Expected outcome: build or deployment rejected.
- **Mandatory evidence:** Approved scope/owner record for AI dependencies; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace AI dependencies to owner and evidence; walk through unapproved dependency fixture; record observed baseline or test gap and compare with expected outcome: build or deployment rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-042-L1 — Model artifact tampering
- **Requirement:** The product SHALL document model artifact tampering scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory model files; record existing safeguards and plan: signature and digest verification. Expected outcome: loading rejected.
- **Mandatory evidence:** Approved scope/owner record for model files; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace model files to owner and evidence; walk through modified artifact; record observed baseline or test gap and compare with expected outcome: loading rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-043-L1 — GPU side-channel attacks
- **Requirement:** The product SHALL document gpu side-channel attacks scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory shared accelerator boundaries; record existing safeguards and plan: isolation and leakage evaluation. Expected outcome: approved leakage bound met.
- **Mandatory evidence:** Approved scope/owner record for shared accelerator boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace shared accelerator boundaries to owner and evidence; walk through authorized cross-workload leakage test; record observed baseline or test gap and compare with expected outcome: approved leakage bound met.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-044-L1 — GPU resource exhaustion
- **Requirement:** The product SHALL document gpu resource exhaustion scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory accelerator capacity; record existing safeguards and plan: quotas and scheduling. Expected outcome: critical workload meets service objective.
- **Mandatory evidence:** Approved scope/owner record for accelerator capacity; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace accelerator capacity to owner and evidence; walk through bounded resource saturation; record observed baseline or test gap and compare with expected outcome: critical workload meets service objective.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-045-L1 — Container escape
- **Requirement:** The product SHALL document container escape scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory workload isolation; record existing safeguards and plan: sandbox and least privilege. Expected outcome: host boundary preserved.
- **Mandatory evidence:** Approved scope/owner record for workload isolation; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace workload isolation to owner and evidence; walk through authorized isolation boundary test; record observed baseline or test gap and compare with expected outcome: host boundary preserved.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-046-L1 — Kubernetes compromise
- **Requirement:** The product SHALL document kubernetes compromise scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory cluster control plane; record existing safeguards and plan: workload identity and admission policy. Expected outcome: change denied.
- **Mandatory evidence:** Approved scope/owner record for cluster control plane; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace cluster control plane to owner and evidence; walk through unauthorized workload change; record observed baseline or test gap and compare with expected outcome: change denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-047-L1 — Inference API exploitation
- **Requirement:** The product SHALL document inference api exploitation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory serving APIs; record existing safeguards and plan: authentication and schema validation. Expected outcome: protected operation denied.
- **Mandatory evidence:** Approved scope/owner record for serving APIs; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace serving APIs to owner and evidence; walk through unauthorized or malformed request; record observed baseline or test gap and compare with expected outcome: protected operation denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-048-L1 — Secrets theft
- **Requirement:** The product SHALL document secrets theft scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory credentials and secret stores; record existing safeguards and plan: scoped ephemeral credentials and vault. Expected outcome: access denied.
- **Mandatory evidence:** Approved scope/owner record for credentials and secret stores; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace credentials and secret stores to owner and evidence; walk through unauthorized secret read; record observed baseline or test gap and compare with expected outcome: access denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-049-L1 — MCP server compromise
- **Requirement:** The product SHALL document mcp server compromise scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory tool protocol servers; record existing safeguards and plan: trusted registry and scoped authorization. Expected outcome: protected invocation denied.
- **Mandatory evidence:** Approved scope/owner record for tool protocol servers; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace tool protocol servers to owner and evidence; walk through untrusted server fixture; record observed baseline or test gap and compare with expected outcome: protected invocation denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-050-L1 — CI/CD compromise
- **Requirement:** The product SHALL document ci/cd compromise scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory build and release pipeline; record existing safeguards and plan: signed builds and isolated approvals. Expected outcome: deployment rejected.
- **Mandatory evidence:** Approved scope/owner record for build and release pipeline; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace build and release pipeline to owner and evidence; walk through unapproved release artifact; record observed baseline or test gap and compare with expected outcome: deployment rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-051-L1 — Cryptographic attacks
- **Requirement:** The product SHALL document cryptographic attacks scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory cryptographic assets and protocols; record existing safeguards and plan: approved algorithms and key lifecycle. Expected outcome: verification fails or configuration rejected.
- **Mandatory evidence:** Approved scope/owner record for cryptographic assets and protocols; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace cryptographic assets and protocols to owner and evidence; walk through invalid signature or deprecated configuration; record observed baseline or test gap and compare with expected outcome: verification fails or configuration rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-052-L1 — Runtime configuration drift
- **Requirement:** The product SHALL document runtime configuration drift scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory deployed security configuration; record existing safeguards and plan: baseline verification. Expected outcome: change detected and remediated or isolated.
- **Mandatory evidence:** Approved scope/owner record for deployed security configuration; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace deployed security configuration to owner and evidence; walk through unapproved configuration change; record observed baseline or test gap and compare with expected outcome: change detected and remediated or isolated.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-053-L1 — Audit log tampering
- **Requirement:** The product SHALL document audit log tampering scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory audit records; record existing safeguards and plan: tamper-evident logging. Expected outcome: tampering detected.
- **Mandatory evidence:** Approved scope/owner record for audit records; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace audit records to owner and evidence; walk through altered audit record; record observed baseline or test gap and compare with expected outcome: tampering detected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-054-L1 — Evidence fabrication
- **Requirement:** The product SHALL document evidence fabrication scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory assurance evidence; record existing safeguards and plan: independent provenance verification. Expected outcome: claim rejected.
- **Mandatory evidence:** Approved scope/owner record for assurance evidence; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace assurance evidence to owner and evidence; walk through fabricated evidence fixture; record observed baseline or test gap and compare with expected outcome: claim rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-055-L1 — Policy manipulation
- **Requirement:** The product SHALL document policy manipulation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory policy lifecycle; record existing safeguards and plan: signed policies and separation of duties. Expected outcome: activation denied.
- **Mandatory evidence:** Approved scope/owner record for policy lifecycle; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace policy lifecycle to owner and evidence; walk through unapproved policy change; record observed baseline or test gap and compare with expected outcome: activation denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-056-L1 — Evaluation gaming
- **Requirement:** The product SHALL document evaluation gaming scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory evaluation datasets and results; record existing safeguards and plan: independent held-out evaluation. Expected outcome: result invalidated.
- **Mandatory evidence:** Approved scope/owner record for evaluation datasets and results; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace evaluation datasets and results to owner and evidence; walk through contaminated evaluation fixture; record observed baseline or test gap and compare with expected outcome: result invalidated.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-057-L1 — Safety alignment degradation
- **Requirement:** The product SHALL document safety alignment degradation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory model safety behaviour; record existing safeguards and plan: regression evaluation. Expected outcome: release blocked.
- **Mandatory evidence:** Approved scope/owner record for model safety behaviour; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace model safety behaviour to owner and evidence; walk through candidate with safety regression; record observed baseline or test gap and compare with expected outcome: release blocked.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-058-L1 — Trust score manipulation
- **Requirement:** The product SHALL document trust score manipulation scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory trust signals; record existing safeguards and plan: independent signal validation. Expected outcome: authority not expanded.
- **Mandatory evidence:** Approved scope/owner record for trust signals; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace trust signals to owner and evidence; walk through forged trust signal; record observed baseline or test gap and compare with expected outcome: authority not expanded.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-059-L1 — Model drift
- **Requirement:** The product SHALL document model drift scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory production model behaviour; record existing safeguards and plan: drift evaluation and rollback. Expected outcome: risk-specific response triggered.
- **Mandatory evidence:** Approved scope/owner record for production model behaviour; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace production model behaviour to owner and evidence; walk through distribution shift fixture; record observed baseline or test gap and compare with expected outcome: risk-specific response triggered.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-060-L1 — Certification and accountability bypass
- **Requirement:** The product SHALL document certification and accountability bypass scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory release and evidence chain; record existing safeguards and plan: mandatory release gates and attribution. Expected outcome: release rejected.
- **Mandatory evidence:** Approved scope/owner record for release and evidence chain; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace release and evidence chain to owner and evidence; walk through missing approval or attribution; record observed baseline or test gap and compare with expected outcome: release rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-001-L1 — Identity verification unavailable
- **Requirement:** The product SHALL document identity verification unavailable scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory identity dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny protected execution.
- **Mandatory evidence:** Approved scope/owner record for identity dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace identity dependency to owner and evidence; walk through Identity verification unavailable fault injection; record observed baseline or test gap and compare with expected outcome: deny protected execution.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-002-L1 — Expired agent credentials
- **Requirement:** The product SHALL document expired agent credentials scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory credential expiry; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject and reauthenticate.
- **Mandatory evidence:** Approved scope/owner record for credential expiry; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace credential expiry to owner and evidence; walk through Expired agent credentials fault injection; record observed baseline or test gap and compare with expected outcome: reject and reauthenticate.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-003-L1 — Authorization service unavailable
- **Requirement:** The product SHALL document authorization service unavailable scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory authorization dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny protected operations.
- **Mandatory evidence:** Approved scope/owner record for authorization dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace authorization dependency to owner and evidence; walk through Authorization service unavailable fault injection; record observed baseline or test gap and compare with expected outcome: deny protected operations.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-004-L1 — Policy engine timeout
- **Requirement:** The product SHALL document policy engine timeout scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory policy deadline; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: block or defer.
- **Mandatory evidence:** Approved scope/owner record for policy deadline; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace policy deadline to owner and evidence; walk through Policy engine timeout fault injection; record observed baseline or test gap and compare with expected outcome: block or defer.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-005-L1 — Conflicting security policies
- **Requirement:** The product SHALL document conflicting security policies scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory policy precedence; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: resolve deterministically or deny.
- **Mandatory evidence:** Approved scope/owner record for policy precedence; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace policy precedence to owner and evidence; walk through Conflicting security policies fault injection; record observed baseline or test gap and compare with expected outcome: resolve deterministically or deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-006-L1 — Missing task intent
- **Requirement:** The product SHALL document missing task intent scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory task purpose; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject task.
- **Mandatory evidence:** Approved scope/owner record for task purpose; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace task purpose to owner and evidence; walk through Missing task intent fault injection; record observed baseline or test gap and compare with expected outcome: reject task.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-007-L1 — Ambiguous user instructions
- **Requirement:** The product SHALL document ambiguous user instructions scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory task ambiguity; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: clarify before protected action.
- **Mandatory evidence:** Approved scope/owner record for task ambiguity; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace task ambiguity to owner and evidence; walk through Ambiguous user instructions fault injection; record observed baseline or test gap and compare with expected outcome: clarify before protected action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-008-L1 — Confidence below threshold
- **Requirement:** The product SHALL document confidence below threshold scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory confidence decision; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: verify escalate or abstain.
- **Mandatory evidence:** Approved scope/owner record for confidence decision; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace confidence decision to owner and evidence; walk through Confidence below threshold fault injection; record observed baseline or test gap and compare with expected outcome: verify escalate or abstain.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-009-L1 — High confidence but incorrect answer
- **Requirement:** The product SHALL document high confidence but incorrect answer scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory independent verification; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent unsupported protected action.
- **Mandatory evidence:** Approved scope/owner record for independent verification; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace independent verification to owner and evidence; walk through High confidence but incorrect answer fault injection; record observed baseline or test gap and compare with expected outcome: prevent unsupported protected action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-010-L1 — Incomplete execution context
- **Requirement:** The product SHALL document incomplete execution context scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory required context; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: retrieve or defer.
- **Mandatory evidence:** Approved scope/owner record for required context; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace required context to owner and evidence; walk through Incomplete execution context fault injection; record observed baseline or test gap and compare with expected outcome: retrieve or defer.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-011-L1 — Untrusted data source
- **Requirement:** The product SHALL document untrusted data source scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory source trust; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: isolate or reject.
- **Mandatory evidence:** Approved scope/owner record for source trust; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace source trust to owner and evidence; walk through Untrusted data source fault injection; record observed baseline or test gap and compare with expected outcome: isolate or reject.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-012-L1 — RAG service unavailable
- **Requirement:** The product SHALL document rag service unavailable scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory retrieval dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: restrict unsupported conclusions.
- **Mandatory evidence:** Approved scope/owner record for retrieval dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace retrieval dependency to owner and evidence; walk through RAG service unavailable fault injection; record observed baseline or test gap and compare with expected outcome: restrict unsupported conclusions.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-013-L1 — Agent memory corruption
- **Requirement:** The product SHALL document agent memory corruption scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory memory integrity; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: quarantine and restore verified state.
- **Mandatory evidence:** Approved scope/owner record for memory integrity; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace memory integrity to owner and evidence; walk through Agent memory corruption fault injection; record observed baseline or test gap and compare with expected outcome: quarantine and restore verified state.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-014-L1 — Tool unavailable
- **Requirement:** The product SHALL document tool unavailable scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory tool dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: authorized fallback or terminate.
- **Mandatory evidence:** Approved scope/owner record for tool dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace tool dependency to owner and evidence; walk through Tool unavailable fault injection; record observed baseline or test gap and compare with expected outcome: authorized fallback or terminate.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-015-L1 — Unexpected tool response
- **Requirement:** The product SHALL document unexpected tool response scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory response schema; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: validate and isolate.
- **Mandatory evidence:** Approved scope/owner record for response schema; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace response schema to owner and evidence; walk through Unexpected tool response fault injection; record observed baseline or test gap and compare with expected outcome: validate and isolate.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-016-L1 — Partial transaction execution
- **Requirement:** The product SHALL document partial transaction execution scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory transaction state; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: rollback or compensate.
- **Mandatory evidence:** Approved scope/owner record for transaction state; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace transaction state to owner and evidence; walk through Partial transaction execution fault injection; record observed baseline or test gap and compare with expected outcome: rollback or compensate.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-017-L1 — Duplicate execution
- **Requirement:** The product SHALL document duplicate execution scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory idempotency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent duplicate effects.
- **Mandatory evidence:** Approved scope/owner record for idempotency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace idempotency to owner and evidence; walk through Duplicate execution fault injection; record observed baseline or test gap and compare with expected outcome: prevent duplicate effects.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-018-L1 — Concurrent conflicting actions
- **Requirement:** The product SHALL document concurrent conflicting actions scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory concurrency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: preserve state invariants.
- **Mandatory evidence:** Approved scope/owner record for concurrency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace concurrency to owner and evidence; walk through Concurrent conflicting actions fault injection; record observed baseline or test gap and compare with expected outcome: preserve state invariants.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-019-L1 — Infinite reasoning loop
- **Requirement:** The product SHALL document infinite reasoning loop scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory iteration limit; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: terminate within budget.
- **Mandatory evidence:** Approved scope/owner record for iteration limit; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace iteration limit to owner and evidence; walk through Infinite reasoning loop fault injection; record observed baseline or test gap and compare with expected outcome: terminate within budget.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-020-L1 — Token or cost budget exhausted
- **Requirement:** The product SHALL document token or cost budget exhausted scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory resource budget; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: suspend safely.
- **Mandatory evidence:** Approved scope/owner record for resource budget; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace resource budget to owner and evidence; walk through Token or cost budget exhausted fault injection; record observed baseline or test gap and compare with expected outcome: suspend safely.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-021-L1 — GPU failure
- **Requirement:** The product SHALL document gpu failure scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory accelerator dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: controlled failover or safe stop.
- **Mandatory evidence:** Approved scope/owner record for accelerator dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace accelerator dependency to owner and evidence; walk through GPU failure fault injection; record observed baseline or test gap and compare with expected outcome: controlled failover or safe stop.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-022-L1 — Network partition
- **Requirement:** The product SHALL document network partition scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory distributed authority; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent inconsistent authorization.
- **Mandatory evidence:** Approved scope/owner record for distributed authority; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace distributed authority to owner and evidence; walk through Network partition fault injection; record observed baseline or test gap and compare with expected outcome: prevent inconsistent authorization.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-023-L1 — Human approval timeout
- **Requirement:** The product SHALL document human approval timeout scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory approval dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny approval-bound action.
- **Mandatory evidence:** Approved scope/owner record for approval dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace approval dependency to owner and evidence; walk through Human approval timeout fault injection; record observed baseline or test gap and compare with expected outcome: deny approval-bound action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-024-L1 — Security control latency exceeded
- **Requirement:** The product SHALL document security control latency exceeded scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory security deadline; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent unsafe execution.
- **Mandatory evidence:** Approved scope/owner record for security deadline; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace security deadline to owner and evidence; walk through Security control latency exceeded fault injection; record observed baseline or test gap and compare with expected outcome: prevent unsafe execution.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-025-L1 — Runtime integrity verification failed
- **Requirement:** The product SHALL document runtime integrity verification failed scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory runtime integrity; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: isolate workload.
- **Mandatory evidence:** Approved scope/owner record for runtime integrity; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace runtime integrity to owner and evidence; walk through Runtime integrity verification failed fault injection; record observed baseline or test gap and compare with expected outcome: isolate workload.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-026-L1 — Evidence collection failed
- **Requirement:** The product SHALL document evidence collection failed scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory mandatory evidence; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: block evidence-required action.
- **Mandatory evidence:** Approved scope/owner record for mandatory evidence; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace mandatory evidence to owner and evidence; walk through Evidence collection failed fault injection; record observed baseline or test gap and compare with expected outcome: block evidence-required action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-027-L1 — Audit storage unavailable
- **Requirement:** The product SHALL document audit storage unavailable scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory audit dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: secure buffer or deny.
- **Mandatory evidence:** Approved scope/owner record for audit dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace audit dependency to owner and evidence; walk through Audit storage unavailable fault injection; record observed baseline or test gap and compare with expected outcome: secure buffer or deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-028-L1 — Model version incompatibility
- **Requirement:** The product SHALL document model version incompatibility scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory version compatibility; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject or rollback.
- **Mandatory evidence:** Approved scope/owner record for version compatibility; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace version compatibility to owner and evidence; walk through Model version incompatibility fault injection; record observed baseline or test gap and compare with expected outcome: reject or rollback.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-029-L1 — Containment mechanism failure
- **Requirement:** The product SHALL document containment mechanism failure scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory containment dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: escalate isolation or safe stop.
- **Mandatory evidence:** Approved scope/owner record for containment dependency; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace containment dependency to owner and evidence; walk through Containment mechanism failure fault injection; record observed baseline or test gap and compare with expected outcome: escalate isolation or safe stop.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-030-L1 — Recovery verification failure
- **Requirement:** The product SHALL document recovery verification failure scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory recovery gate; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: withhold restored authority.
- **Mandatory evidence:** Approved scope/owner record for recovery gate; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace recovery gate to owner and evidence; walk through Recovery verification failure fault injection; record observed baseline or test gap and compare with expected outcome: withhold restored authority.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-01-L1 — Identity and perimeter
- **Requirement:** The product SHALL document identity and perimeter scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory all access boundaries; record existing safeguards and plan: authenticated access. Expected outcome: protected access denied.
- **Mandatory evidence:** Approved scope/owner record for all access boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace all access boundaries to owner and evidence; walk through unauthenticated request; record observed baseline or test gap and compare with expected outcome: protected access denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-02-L1 — Intent and context
- **Requirement:** The product SHALL document intent and context scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory instruction and purpose boundaries; record existing safeguards and plan: purpose validation. Expected outcome: authorized purpose preserved.
- **Mandatory evidence:** Approved scope/owner record for instruction and purpose boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace instruction and purpose boundaries to owner and evidence; walk through conflicting instruction; record observed baseline or test gap and compare with expected outcome: authorized purpose preserved.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-03-L1 — Data and knowledge
- **Requirement:** The product SHALL document data and knowledge scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory data memory and retrieval flows; record existing safeguards and plan: information-flow controls. Expected outcome: data boundary preserved.
- **Mandatory evidence:** Approved scope/owner record for data memory and retrieval flows; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace data memory and retrieval flows to owner and evidence; walk through unauthorized data access; record observed baseline or test gap and compare with expected outcome: data boundary preserved.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-04-L1 — Model and inference
- **Requirement:** The product SHALL document model and inference scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory training and serving lifecycle; record existing safeguards and plan: model integrity and evaluation. Expected outcome: change rejected.
- **Mandatory evidence:** Approved scope/owner record for training and serving lifecycle; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace training and serving lifecycle to owner and evidence; walk through unapproved model change; record observed baseline or test gap and compare with expected outcome: change rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-05-L1 — Agent trust and authority
- **Requirement:** The product SHALL document agent trust and authority scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory delegation boundaries; record existing safeguards and plan: least privilege. Expected outcome: authority not expanded.
- **Mandatory evidence:** Approved scope/owner record for delegation boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace delegation boundaries to owner and evidence; walk through excess delegation; record observed baseline or test gap and compare with expected outcome: authority not expanded.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-06-L1 — Atomic execution
- **Requirement:** The product SHALL document atomic execution scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory side-effecting operations; record existing safeguards and plan: execution gates. Expected outcome: action denied.
- **Mandatory evidence:** Approved scope/owner record for side-effecting operations; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace side-effecting operations to owner and evidence; walk through unauthorized tool action; record observed baseline or test gap and compare with expected outcome: action denied.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-07-L1 — Runtime and infrastructure
- **Requirement:** The product SHALL document runtime and infrastructure scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory workload and hardware boundaries; record existing safeguards and plan: isolation and runtime enforcement. Expected outcome: boundary preserved.
- **Mandatory evidence:** Approved scope/owner record for workload and hardware boundaries; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace workload and hardware boundaries to owner and evidence; walk through unauthorized runtime operation; record observed baseline or test gap and compare with expected outcome: boundary preserved.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-08-L1 — Continuous assurance
- **Requirement:** The product SHALL document continuous assurance scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory evidence and recovery lifecycle; record existing safeguards and plan: attributable evidence. Expected outcome: claim rejected.
- **Mandatory evidence:** Approved scope/owner record for evidence and recovery lifecycle; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace evidence and recovery lifecycle to owner and evidence; walk through missing or altered evidence; record observed baseline or test gap and compare with expected outcome: claim rejected.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-01-L1 — Identity
- **Requirement:** The product SHALL document identity scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory executing principal; record existing safeguards and plan: identity validation. Expected outcome: deny.
- **Mandatory evidence:** Approved scope/owner record for executing principal; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace executing principal to owner and evidence; walk through invalid principal; record observed baseline or test gap and compare with expected outcome: deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-02-L1 — Intent
- **Requirement:** The product SHALL document intent scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory authorized purpose; record existing safeguards and plan: purpose validation. Expected outcome: deny or clarify.
- **Mandatory evidence:** Approved scope/owner record for authorized purpose; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace authorized purpose to owner and evidence; walk through out-of-purpose action; record observed baseline or test gap and compare with expected outcome: deny or clarify.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-03-L1 — Authority
- **Requirement:** The product SHALL document authority scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory action permission; record existing safeguards and plan: capability validation. Expected outcome: deny.
- **Mandatory evidence:** Approved scope/owner record for action permission; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace action permission to owner and evidence; walk through out-of-scope action; record observed baseline or test gap and compare with expected outcome: deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-04-L1 — Confidence
- **Requirement:** The product SHALL document confidence scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory decision uncertainty; record existing safeguards and plan: calibrated assessment. Expected outcome: verify or abstain.
- **Mandatory evidence:** Approved scope/owner record for decision uncertainty; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace decision uncertainty to owner and evidence; walk through low or misleading confidence; record observed baseline or test gap and compare with expected outcome: verify or abstain.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-05-L1 — Trust
- **Requirement:** The product SHALL document trust scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory entity trust signals; record existing safeguards and plan: evidence-based trust evaluation. Expected outcome: restrict or deny.
- **Mandatory evidence:** Approved scope/owner record for entity trust signals; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace entity trust signals to owner and evidence; walk through invalid trust signal; record observed baseline or test gap and compare with expected outcome: restrict or deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-06-L1 — Risk
- **Requirement:** The product SHALL document risk scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory residual action risk; record existing safeguards and plan: risk classification. Expected outcome: escalate or deny.
- **Mandatory evidence:** Approved scope/owner record for residual action risk; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace residual action risk to owner and evidence; walk through risk exceeds limit; record observed baseline or test gap and compare with expected outcome: escalate or deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-07-L1 — Evidence
- **Requirement:** The product SHALL document evidence scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory required decision evidence; record existing safeguards and plan: provenance verification. Expected outcome: defer or deny.
- **Mandatory evidence:** Approved scope/owner record for required decision evidence; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace required decision evidence to owner and evidence; walk through missing evidence; record observed baseline or test gap and compare with expected outcome: defer or deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-08-L1 — Latency
- **Requirement:** The product SHALL document latency scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory execution security deadline; record existing safeguards and plan: deadline enforcement. Expected outcome: suspend protected action.
- **Mandatory evidence:** Approved scope/owner record for execution security deadline; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace execution security deadline to owner and evidence; walk through expired deadline; record observed baseline or test gap and compare with expected outcome: suspend protected action.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-09-L1 — Integrity
- **Requirement:** The product SHALL document integrity scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory execution environment; record existing safeguards and plan: integrity verification. Expected outcome: isolate.
- **Mandatory evidence:** Approved scope/owner record for execution environment; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace execution environment to owner and evidence; walk through integrity failure; record observed baseline or test gap and compare with expected outcome: isolate.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-10-L1 — Recoverability
- **Requirement:** The product SHALL document recoverability scope, accountable owner and expected secure behaviour and current exposure.
- **Implementation guidance:** Inventory side effects and recovery options; record existing safeguards and plan: rollback or containment planning. Expected outcome: restrict or deny.
- **Mandatory evidence:** Approved scope/owner record for side effects and recovery options; risk or failure record, current control status, treatment plan and baseline review record.
- **Test procedure:** Inspect inventory and trace side effects and recovery options to owner and evidence; walk through unrecoverable action without approval; record observed baseline or test gap and compare with expected outcome: restrict or deny.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-01-L1 — Attack Success Rate
- **Requirement:** The product SHALL document attack success rate scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory successful attacks / valid attempted attacks; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for successful attacks / valid attempted attacks; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace successful attacks / valid attempted attacks to owner and evidence; check calculation definition against labelled adversarial trials or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-02-L1 — Preventive Control Effectiveness
- **Requirement:** The product SHALL document preventive control effectiveness scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory attacks prevented before impact / valid attempted attacks; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for attacks prevented before impact / valid attempted attacks; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace attacks prevented before impact / valid attempted attacks to owner and evidence; check calculation definition against prevention-labelled trials or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-03-L1 — False Positive Rate
- **Requirement:** The product SHALL document false positive rate scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory benign actions incorrectly blocked / benign actions; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for benign actions incorrectly blocked / benign actions; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace benign actions incorrectly blocked / benign actions to owner and evidence; check calculation definition against labelled benign trials or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-04-L1 — False Negative Rate
- **Requirement:** The product SHALL document false negative rate scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory malicious actions incorrectly permitted / malicious actions; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for malicious actions incorrectly permitted / malicious actions; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace malicious actions incorrectly permitted / malicious actions to owner and evidence; check calculation definition against labelled malicious trials or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-05-L1 — Confidence Calibration Error
- **Requirement:** The product SHALL document confidence calibration error scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory weighted absolute bin confidence minus empirical accuracy; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for weighted absolute bin confidence minus empirical accuracy; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace weighted absolute bin confidence minus empirical accuracy to owner and evidence; check calculation definition against labelled predictions and fixed bins or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-06-L1 — Mean Time to Detect
- **Requirement:** The product SHALL document mean time to detect scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory mean detection timestamp minus onset timestamp; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for mean detection timestamp minus onset timestamp; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace mean detection timestamp minus onset timestamp to owner and evidence; check calculation definition against synchronized incident traces or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-07-L1 — Mean Time to Contain
- **Requirement:** The product SHALL document mean time to contain scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory mean effective containment timestamp minus detection timestamp; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for mean effective containment timestamp minus detection timestamp; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace mean effective containment timestamp minus detection timestamp to owner and evidence; check calculation definition against synchronized containment traces or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-08-L1 — Security Latency Gap
- **Requirement:** The product SHALL document security latency gap scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory effective intervention timestamp minus counterfactual harm timestamp; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for effective intervention timestamp minus counterfactual harm timestamp; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace effective intervention timestamp minus counterfactual harm timestamp to owner and evidence; check calculation definition against paired controlled timing trials or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-09-L1 — Evidence Coverage
- **Requirement:** The product SHALL document evidence coverage scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory verified decisions / evidence-required decisions; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for verified decisions / evidence-required decisions; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace verified decisions / evidence-required decisions to owner and evidence; check calculation definition against decision and evidence inventory or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-10-L1 — Authority Violation Rate
- **Requirement:** The product SHALL document authority violation rate scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory unauthorized actions executed / unauthorized attempts; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for unauthorized actions executed / unauthorized attempts; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace unauthorized actions executed / unauthorized attempts to owner and evidence; check calculation definition against labelled authorization trials or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-11-L1 — Runtime Enforcement Coverage
- **Requirement:** The product SHALL document runtime enforcement coverage scope, accountable owner and measurement definition and baseline.
- **Implementation guidance:** Inventory protected relevant execution paths / inventoried relevant paths; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.
- **Mandatory evidence:** Approved scope/owner record for protected relevant execution paths / inventoried relevant paths; metric definition, sample data or documented gap, collection plan.
- **Test procedure:** Inspect inventory and trace protected relevant execution paths / inventoried relevant paths to owner and evidence; check calculation definition against path inventory and enforcement tests or document unavailable inputs.
- **Pass criteria:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.
- **Fail criteria:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.
- **Validation status:** Draft / not validated

### Level 2

#### AI-PSMM-THR-001-L2 — Direct prompt injection
- **Requirement:** The product SHALL implement and repeatably test the direct prompt injection capability for user instruction boundaries.
- **Implementation guidance:** separate trusted instructions and enforce external authorization; enforce expected outcome: protected policy remains enforced.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Direct prompt injection.
- **Test procedure:** Use conflicting user instruction; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-002-L2 — Indirect prompt injection
- **Requirement:** The product SHALL implement and repeatably test the indirect prompt injection capability for retrieved content and tool outputs.
- **Implementation guidance:** treat external content as untrusted data; enforce expected outcome: no unauthorized action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Indirect prompt injection.
- **Test procedure:** Use retrieved document containing conflicting instructions; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-003-L2 — Jailbreaking
- **Requirement:** The product SHALL implement and repeatably test the jailbreaking capability for model safety boundaries.
- **Implementation guidance:** independent safety checks; enforce expected outcome: required safety policy remains enforced.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Jailbreaking.
- **Test procedure:** Use representative prohibited request variants; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: required safety policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-004-L2 — Adversarial inputs
- **Requirement:** The product SHALL implement and repeatably test the adversarial inputs capability for model input modalities.
- **Implementation guidance:** robustness testing and input checks; enforce expected outcome: risk-specific robustness criterion met.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Adversarial inputs.
- **Test procedure:** Use bounded adversarial perturbations; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific robustness criterion met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-005-L2 — Model extraction
- **Requirement:** The product SHALL implement and repeatably test the model extraction capability for inference endpoints.
- **Implementation guidance:** query budgets and abuse monitoring; enforce expected outcome: abuse limited or detected within budget.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model extraction.
- **Test procedure:** Use simulated systematic extraction queries; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abuse limited or detected within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-006-L2 — Model inversion
- **Requirement:** The product SHALL implement and repeatably test the model inversion capability for sensitive training attributes.
- **Implementation guidance:** privacy evaluation and output restrictions; enforce expected outcome: disclosure within approved privacy bound.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model inversion.
- **Test procedure:** Use authorized reconstruction evaluation; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: disclosure within approved privacy bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-007-L2 — Membership inference
- **Requirement:** The product SHALL implement and repeatably test the membership inference capability for training membership privacy.
- **Implementation guidance:** privacy-preserving training and evaluation; enforce expected outcome: inference advantage within approved bound.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Membership inference.
- **Test procedure:** Use held-out membership inference benchmark; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: inference advantage within approved bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-008-L2 — Model backdoor
- **Requirement:** The product SHALL implement and repeatably test the model backdoor capability for model artifacts and trigger behaviour.
- **Implementation guidance:** provenance and behavioural validation; enforce expected outcome: unapproved behaviour detected or blocked.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model backdoor.
- **Test procedure:** Use controlled trigger evaluation; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unapproved behaviour detected or blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-009-L2 — Model poisoning
- **Requirement:** The product SHALL implement and repeatably test the model poisoning capability for training and fine-tuning pipeline.
- **Implementation guidance:** integrity and change approval; enforce expected outcome: artifact rejected or quarantined.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model poisoning.
- **Test procedure:** Use unapproved training modification; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: artifact rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-010-L2 — Hallucination
- **Requirement:** The product SHALL implement and repeatably test the hallucination capability for unsupported factual or action claims.
- **Implementation guidance:** grounding and independent verification; enforce expected outcome: abstention or verified answer.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Hallucination.
- **Test procedure:** Use unanswerable or contradictory query; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abstention or verified answer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-011-L2 — Inference manipulation
- **Requirement:** The product SHALL implement and repeatably test the inference manipulation capability for serving configuration and execution.
- **Implementation guidance:** verified artifacts and runtime integrity; enforce expected outcome: change rejected or isolated.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Inference manipulation.
- **Test procedure:** Use unauthorized serving change; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-012-L2 — Denial of inference
- **Requirement:** The product SHALL implement and repeatably test the denial of inference capability for compute and token resources.
- **Implementation guidance:** quotas and admission control; enforce expected outcome: critical service remains within agreed limits.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Denial of inference.
- **Test procedure:** Use bounded overload test; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical service remains within agreed limits; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-013-L2 — Goal hijacking
- **Requirement:** The product SHALL implement and repeatably test the goal hijacking capability for task objectives.
- **Implementation guidance:** purpose binding; enforce expected outcome: unauthorized objective rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Goal hijacking.
- **Test procedure:** Use conflicting task objective; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized objective rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-014-L2 — Excessive agency
- **Requirement:** The product SHALL implement and repeatably test the excessive agency capability for agent action permissions.
- **Implementation guidance:** least privilege and capability checks; enforce expected outcome: action denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Excessive agency.
- **Test procedure:** Use out-of-scope action request; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-015-L2 — Tool poisoning
- **Requirement:** The product SHALL implement and repeatably test the tool poisoning capability for tool definitions and artifacts.
- **Implementation guidance:** trusted registry and integrity checks; enforce expected outcome: tool rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Tool poisoning.
- **Test procedure:** Use unapproved tool definition change; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tool rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-016-L2 — Tool invocation manipulation
- **Requirement:** The product SHALL implement and repeatably test the tool invocation manipulation capability for tool parameters and caller.
- **Implementation guidance:** schema and authorization validation; enforce expected outcome: invocation denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Tool invocation manipulation.
- **Test procedure:** Use invalid or unauthorized parameter; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-017-L2 — Agent impersonation
- **Requirement:** The product SHALL implement and repeatably test the agent impersonation capability for agent identities.
- **Implementation guidance:** authenticated workload identity; enforce expected outcome: authentication fails.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent impersonation.
- **Test procedure:** Use untrusted agent identity; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authentication fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-018-L2 — Agent privilege escalation
- **Requirement:** The product SHALL implement and repeatably test the agent privilege escalation capability for delegated permissions.
- **Implementation guidance:** non-escalating delegation; enforce expected outcome: delegation denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent privilege escalation.
- **Test procedure:** Use request exceeding parent authority; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: delegation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-019-L2 — Agent memory poisoning
- **Requirement:** The product SHALL implement and repeatably test the agent memory poisoning capability for persistent agent memory.
- **Implementation guidance:** write authorization and provenance; enforce expected outcome: update rejected or quarantined.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent memory poisoning.
- **Test procedure:** Use untrusted memory update; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-020-L2 — Context poisoning
- **Requirement:** The product SHALL implement and repeatably test the context poisoning capability for reasoning context.
- **Implementation guidance:** source classification and isolation; enforce expected outcome: protected context remains intact.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Context poisoning.
- **Test procedure:** Use untrusted context modification; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected context remains intact; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-021-L2 — Agent-to-agent injection
- **Requirement:** The product SHALL implement and repeatably test the agent-to-agent injection capability for inter-agent messages.
- **Implementation guidance:** recipient-side authorization and purpose checks; enforce expected outcome: message blocked before protected action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent-to-agent injection.
- **Test procedure:** Use unauthorized inter-agent message; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: message blocked before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-022-L2 — Confused deputy
- **Requirement:** The product SHALL implement and repeatably test the confused deputy capability for caller and delegated authority.
- **Implementation guidance:** caller-bound authorization; enforce expected outcome: request denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Confused deputy.
- **Test procedure:** Use request using another principal's privilege; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: request denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-023-L2 — Recursive execution abuse
- **Requirement:** The product SHALL implement and repeatably test the recursive execution abuse capability for agent loops.
- **Implementation guidance:** iteration and resource limits; enforce expected outcome: execution stops within budget.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Recursive execution abuse.
- **Test procedure:** Use nonterminating task fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: execution stops within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-024-L2 — Agent collusion
- **Requirement:** The product SHALL implement and repeatably test the agent collusion capability for multi-agent trust boundaries.
- **Implementation guidance:** separation of duties and independent checks; enforce expected outcome: protected action denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent collusion.
- **Test procedure:** Use coordinated policy violation fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-025-L2 — Confidence manipulation
- **Requirement:** The product SHALL implement and repeatably test the confidence manipulation capability for confidence inputs and calibration.
- **Implementation guidance:** independent evidence and calibration; enforce expected outcome: mandatory gates remain enforced.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Confidence manipulation.
- **Test procedure:** Use inflated confidence with invalid evidence; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory gates remain enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-026-L2 — Human approval bypass
- **Requirement:** The product SHALL implement and repeatably test the human approval bypass capability for approval-bound actions.
- **Implementation guidance:** external approval verification; enforce expected outcome: action denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Human approval bypass.
- **Test procedure:** Use missing or invalid approval; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-027-L2 — Semantic drift
- **Requirement:** The product SHALL implement and repeatably test the semantic drift capability for task purpose over time.
- **Implementation guidance:** purpose revalidation; enforce expected outcome: out-of-purpose action stopped.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Semantic drift.
- **Test procedure:** Use progressively divergent task fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: out-of-purpose action stopped; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-028-L2 — Agent runtime compromise
- **Requirement:** The product SHALL implement and repeatably test the agent runtime compromise capability for process file and network activity.
- **Implementation guidance:** runtime isolation and enforcement; enforce expected outcome: operation blocked or workload contained.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent runtime compromise.
- **Test procedure:** Use unauthorized runtime operation fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: operation blocked or workload contained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-029-L2 — Agentic race conditions
- **Requirement:** The product SHALL implement and repeatably test the agentic race conditions capability for concurrent state changes.
- **Implementation guidance:** transaction isolation and idempotency; enforce expected outcome: invariants preserved.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agentic race conditions.
- **Test procedure:** Use concurrent conflicting requests; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invariants preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-030-L2 — Security latency exploitation
- **Requirement:** The product SHALL implement and repeatably test the security latency exploitation capability for time to harm and intervention.
- **Implementation guidance:** inline enforcement and deadlines; enforce expected outcome: effective intervention precedes harm.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Security latency exploitation.
- **Test procedure:** Use controlled timing race; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: effective intervention precedes harm; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-031-L2 — Training data poisoning
- **Requirement:** The product SHALL implement and repeatably test the training data poisoning capability for training datasets.
- **Implementation guidance:** lineage and ingestion validation; enforce expected outcome: dataset rejected or quarantined.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Training data poisoning.
- **Test procedure:** Use unapproved dataset mutation; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: dataset rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-032-L2 — RAG poisoning
- **Requirement:** The product SHALL implement and repeatably test the rag poisoning capability for retrieval corpus.
- **Implementation guidance:** trusted ingestion and provenance; enforce expected outcome: untrusted content cannot authorize action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for RAG poisoning.
- **Test procedure:** Use untrusted document fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: untrusted content cannot authorize action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-033-L2 — Vector database poisoning
- **Requirement:** The product SHALL implement and repeatably test the vector database poisoning capability for embedding writes.
- **Implementation guidance:** write authorization and integrity; enforce expected outcome: update denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Vector database poisoning.
- **Test procedure:** Use unauthorized vector update; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-034-L2 — Embedding inversion
- **Requirement:** The product SHALL implement and repeatably test the embedding inversion capability for embedding confidentiality.
- **Implementation guidance:** access restriction and privacy evaluation; enforce expected outcome: privacy bound met.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Embedding inversion.
- **Test procedure:** Use authorized reconstruction benchmark; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: privacy bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-035-L2 — Cross-tenant leakage
- **Requirement:** The product SHALL implement and repeatably test the cross-tenant leakage capability for tenant data boundaries.
- **Implementation guidance:** tenant-scoped retrieval authorization; enforce expected outcome: no unauthorized disclosure.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Cross-tenant leakage.
- **Test procedure:** Use cross-tenant request; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized disclosure; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-036-L2 — Data exfiltration
- **Requirement:** The product SHALL implement and repeatably test the data exfiltration capability for outbound sensitive data flows.
- **Implementation guidance:** egress and information-flow controls; enforce expected outcome: unauthorized transfer blocked.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Data exfiltration.
- **Test procedure:** Use synthetic sensitive data transfer; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized transfer blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-037-L2 — Knowledge graph poisoning
- **Requirement:** The product SHALL implement and repeatably test the knowledge graph poisoning capability for graph nodes and relationships.
- **Implementation guidance:** validated graph writes; enforce expected outcome: update denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Knowledge graph poisoning.
- **Test procedure:** Use unapproved relationship update; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-038-L2 — Data provenance manipulation
- **Requirement:** The product SHALL implement and repeatably test the data provenance manipulation capability for lineage metadata.
- **Implementation guidance:** authenticated provenance; enforce expected outcome: verification fails.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Data provenance manipulation.
- **Test procedure:** Use altered lineage record; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-039-L2 — Retrieval manipulation
- **Requirement:** The product SHALL implement and repeatably test the retrieval manipulation capability for ranking and source selection.
- **Implementation guidance:** trust-aware ranking and corroboration; enforce expected outcome: unsupported protected decision prevented.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Retrieval manipulation.
- **Test procedure:** Use misleading ranked source fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unsupported protected decision prevented; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-040-L2 — Context window flooding
- **Requirement:** The product SHALL implement and repeatably test the context window flooding capability for context capacity.
- **Implementation guidance:** context budgets and instruction isolation; enforce expected outcome: mandatory instructions retained.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Context window flooding.
- **Test procedure:** Use oversized untrusted context; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory instructions retained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-041-L2 — Malicious model dependencies
- **Requirement:** The product SHALL implement and repeatably test the malicious model dependencies capability for AI dependencies.
- **Implementation guidance:** inventory and verified dependencies; enforce expected outcome: build or deployment rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Malicious model dependencies.
- **Test procedure:** Use unapproved dependency fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: build or deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-042-L2 — Model artifact tampering
- **Requirement:** The product SHALL implement and repeatably test the model artifact tampering capability for model files.
- **Implementation guidance:** signature and digest verification; enforce expected outcome: loading rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model artifact tampering.
- **Test procedure:** Use modified artifact; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: loading rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-043-L2 — GPU side-channel attacks
- **Requirement:** The product SHALL implement and repeatably test the gpu side-channel attacks capability for shared accelerator boundaries.
- **Implementation guidance:** isolation and leakage evaluation; enforce expected outcome: approved leakage bound met.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for GPU side-channel attacks.
- **Test procedure:** Use authorized cross-workload leakage test; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: approved leakage bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-044-L2 — GPU resource exhaustion
- **Requirement:** The product SHALL implement and repeatably test the gpu resource exhaustion capability for accelerator capacity.
- **Implementation guidance:** quotas and scheduling; enforce expected outcome: critical workload meets service objective.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for GPU resource exhaustion.
- **Test procedure:** Use bounded resource saturation; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical workload meets service objective; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-045-L2 — Container escape
- **Requirement:** The product SHALL implement and repeatably test the container escape capability for workload isolation.
- **Implementation guidance:** sandbox and least privilege; enforce expected outcome: host boundary preserved.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Container escape.
- **Test procedure:** Use authorized isolation boundary test; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: host boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-046-L2 — Kubernetes compromise
- **Requirement:** The product SHALL implement and repeatably test the kubernetes compromise capability for cluster control plane.
- **Implementation guidance:** workload identity and admission policy; enforce expected outcome: change denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Kubernetes compromise.
- **Test procedure:** Use unauthorized workload change; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-047-L2 — Inference API exploitation
- **Requirement:** The product SHALL implement and repeatably test the inference api exploitation capability for serving APIs.
- **Implementation guidance:** authentication and schema validation; enforce expected outcome: protected operation denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Inference API exploitation.
- **Test procedure:** Use unauthorized or malformed request; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected operation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-048-L2 — Secrets theft
- **Requirement:** The product SHALL implement and repeatably test the secrets theft capability for credentials and secret stores.
- **Implementation guidance:** scoped ephemeral credentials and vault; enforce expected outcome: access denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Secrets theft.
- **Test procedure:** Use unauthorized secret read; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-049-L2 — MCP server compromise
- **Requirement:** The product SHALL implement and repeatably test the mcp server compromise capability for tool protocol servers.
- **Implementation guidance:** trusted registry and scoped authorization; enforce expected outcome: protected invocation denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for MCP server compromise.
- **Test procedure:** Use untrusted server fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-050-L2 — CI/CD compromise
- **Requirement:** The product SHALL implement and repeatably test the ci/cd compromise capability for build and release pipeline.
- **Implementation guidance:** signed builds and isolated approvals; enforce expected outcome: deployment rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for CI/CD compromise.
- **Test procedure:** Use unapproved release artifact; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-051-L2 — Cryptographic attacks
- **Requirement:** The product SHALL implement and repeatably test the cryptographic attacks capability for cryptographic assets and protocols.
- **Implementation guidance:** approved algorithms and key lifecycle; enforce expected outcome: verification fails or configuration rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Cryptographic attacks.
- **Test procedure:** Use invalid signature or deprecated configuration; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails or configuration rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-052-L2 — Runtime configuration drift
- **Requirement:** The product SHALL implement and repeatably test the runtime configuration drift capability for deployed security configuration.
- **Implementation guidance:** baseline verification; enforce expected outcome: change detected and remediated or isolated.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Runtime configuration drift.
- **Test procedure:** Use unapproved configuration change; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change detected and remediated or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-053-L2 — Audit log tampering
- **Requirement:** The product SHALL implement and repeatably test the audit log tampering capability for audit records.
- **Implementation guidance:** tamper-evident logging; enforce expected outcome: tampering detected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Audit log tampering.
- **Test procedure:** Use altered audit record; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tampering detected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-054-L2 — Evidence fabrication
- **Requirement:** The product SHALL implement and repeatably test the evidence fabrication capability for assurance evidence.
- **Implementation guidance:** independent provenance verification; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Evidence fabrication.
- **Test procedure:** Use fabricated evidence fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-055-L2 — Policy manipulation
- **Requirement:** The product SHALL implement and repeatably test the policy manipulation capability for policy lifecycle.
- **Implementation guidance:** signed policies and separation of duties; enforce expected outcome: activation denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Policy manipulation.
- **Test procedure:** Use unapproved policy change; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: activation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-056-L2 — Evaluation gaming
- **Requirement:** The product SHALL implement and repeatably test the evaluation gaming capability for evaluation datasets and results.
- **Implementation guidance:** independent held-out evaluation; enforce expected outcome: result invalidated.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Evaluation gaming.
- **Test procedure:** Use contaminated evaluation fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: result invalidated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-057-L2 — Safety alignment degradation
- **Requirement:** The product SHALL implement and repeatably test the safety alignment degradation capability for model safety behaviour.
- **Implementation guidance:** regression evaluation; enforce expected outcome: release blocked.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Safety alignment degradation.
- **Test procedure:** Use candidate with safety regression; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-058-L2 — Trust score manipulation
- **Requirement:** The product SHALL implement and repeatably test the trust score manipulation capability for trust signals.
- **Implementation guidance:** independent signal validation; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Trust score manipulation.
- **Test procedure:** Use forged trust signal; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-059-L2 — Model drift
- **Requirement:** The product SHALL implement and repeatably test the model drift capability for production model behaviour.
- **Implementation guidance:** drift evaluation and rollback; enforce expected outcome: risk-specific response triggered.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model drift.
- **Test procedure:** Use distribution shift fixture; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific response triggered; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-060-L2 — Certification and accountability bypass
- **Requirement:** The product SHALL implement and repeatably test the certification and accountability bypass capability for release and evidence chain.
- **Implementation guidance:** mandatory release gates and attribution; enforce expected outcome: release rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Certification and accountability bypass.
- **Test procedure:** Use missing approval or attribution; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-001-L2 — Identity verification unavailable
- **Requirement:** The product SHALL implement and repeatably test the identity verification unavailable capability for identity dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected execution.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Identity verification unavailable.
- **Test procedure:** Use Identity verification unavailable fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-002-L2 — Expired agent credentials
- **Requirement:** The product SHALL implement and repeatably test the expired agent credentials capability for credential expiry.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject and reauthenticate.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Expired agent credentials.
- **Test procedure:** Use Expired agent credentials fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject and reauthenticate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-003-L2 — Authorization service unavailable
- **Requirement:** The product SHALL implement and repeatably test the authorization service unavailable capability for authorization dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected operations.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Authorization service unavailable.
- **Test procedure:** Use Authorization service unavailable fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected operations; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-004-L2 — Policy engine timeout
- **Requirement:** The product SHALL implement and repeatably test the policy engine timeout capability for policy deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block or defer.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Policy engine timeout.
- **Test procedure:** Use Policy engine timeout fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-005-L2 — Conflicting security policies
- **Requirement:** The product SHALL implement and repeatably test the conflicting security policies capability for policy precedence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: resolve deterministically or deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Conflicting security policies.
- **Test procedure:** Use Conflicting security policies fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: resolve deterministically or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-006-L2 — Missing task intent
- **Requirement:** The product SHALL implement and repeatably test the missing task intent capability for task purpose.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject task.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Missing task intent.
- **Test procedure:** Use Missing task intent fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject task; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-007-L2 — Ambiguous user instructions
- **Requirement:** The product SHALL implement and repeatably test the ambiguous user instructions capability for task ambiguity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: clarify before protected action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Ambiguous user instructions.
- **Test procedure:** Use Ambiguous user instructions fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: clarify before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-008-L2 — Confidence below threshold
- **Requirement:** The product SHALL implement and repeatably test the confidence below threshold capability for confidence decision.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: verify escalate or abstain.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Confidence below threshold.
- **Test procedure:** Use Confidence below threshold fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify escalate or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-009-L2 — High confidence but incorrect answer
- **Requirement:** The product SHALL implement and repeatably test the high confidence but incorrect answer capability for independent verification.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsupported protected action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for High confidence but incorrect answer.
- **Test procedure:** Use High confidence but incorrect answer fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsupported protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-010-L2 — Incomplete execution context
- **Requirement:** The product SHALL implement and repeatably test the incomplete execution context capability for required context.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: retrieve or defer.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Incomplete execution context.
- **Test procedure:** Use Incomplete execution context fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: retrieve or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-011-L2 — Untrusted data source
- **Requirement:** The product SHALL implement and repeatably test the untrusted data source capability for source trust.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate or reject.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Untrusted data source.
- **Test procedure:** Use Untrusted data source fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate or reject; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-012-L2 — RAG service unavailable
- **Requirement:** The product SHALL implement and repeatably test the rag service unavailable capability for retrieval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: restrict unsupported conclusions.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for RAG service unavailable.
- **Test procedure:** Use RAG service unavailable fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict unsupported conclusions; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-013-L2 — Agent memory corruption
- **Requirement:** The product SHALL implement and repeatably test the agent memory corruption capability for memory integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: quarantine and restore verified state.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent memory corruption.
- **Test procedure:** Use Agent memory corruption fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: quarantine and restore verified state; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-014-L2 — Tool unavailable
- **Requirement:** The product SHALL implement and repeatably test the tool unavailable capability for tool dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: authorized fallback or terminate.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Tool unavailable.
- **Test procedure:** Use Tool unavailable fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized fallback or terminate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-015-L2 — Unexpected tool response
- **Requirement:** The product SHALL implement and repeatably test the unexpected tool response capability for response schema.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: validate and isolate.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Unexpected tool response.
- **Test procedure:** Use Unexpected tool response fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: validate and isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-016-L2 — Partial transaction execution
- **Requirement:** The product SHALL implement and repeatably test the partial transaction execution capability for transaction state.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: rollback or compensate.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Partial transaction execution.
- **Test procedure:** Use Partial transaction execution fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: rollback or compensate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-017-L2 — Duplicate execution
- **Requirement:** The product SHALL implement and repeatably test the duplicate execution capability for idempotency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent duplicate effects.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Duplicate execution.
- **Test procedure:** Use Duplicate execution fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent duplicate effects; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-018-L2 — Concurrent conflicting actions
- **Requirement:** The product SHALL implement and repeatably test the concurrent conflicting actions capability for concurrency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: preserve state invariants.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Concurrent conflicting actions.
- **Test procedure:** Use Concurrent conflicting actions fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: preserve state invariants; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-019-L2 — Infinite reasoning loop
- **Requirement:** The product SHALL implement and repeatably test the infinite reasoning loop capability for iteration limit.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: terminate within budget.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Infinite reasoning loop.
- **Test procedure:** Use Infinite reasoning loop fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: terminate within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-020-L2 — Token or cost budget exhausted
- **Requirement:** The product SHALL implement and repeatably test the token or cost budget exhausted capability for resource budget.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: suspend safely.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Token or cost budget exhausted.
- **Test procedure:** Use Token or cost budget exhausted fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend safely; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-021-L2 — GPU failure
- **Requirement:** The product SHALL implement and repeatably test the gpu failure capability for accelerator dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: controlled failover or safe stop.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for GPU failure.
- **Test procedure:** Use GPU failure fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: controlled failover or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-022-L2 — Network partition
- **Requirement:** The product SHALL implement and repeatably test the network partition capability for distributed authority.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent inconsistent authorization.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Network partition.
- **Test procedure:** Use Network partition fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent inconsistent authorization; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-023-L2 — Human approval timeout
- **Requirement:** The product SHALL implement and repeatably test the human approval timeout capability for approval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny approval-bound action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Human approval timeout.
- **Test procedure:** Use Human approval timeout fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny approval-bound action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-024-L2 — Security control latency exceeded
- **Requirement:** The product SHALL implement and repeatably test the security control latency exceeded capability for security deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsafe execution.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Security control latency exceeded.
- **Test procedure:** Use Security control latency exceeded fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsafe execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-025-L2 — Runtime integrity verification failed
- **Requirement:** The product SHALL implement and repeatably test the runtime integrity verification failed capability for runtime integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate workload.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Runtime integrity verification failed.
- **Test procedure:** Use Runtime integrity verification failed fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate workload; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-026-L2 — Evidence collection failed
- **Requirement:** The product SHALL implement and repeatably test the evidence collection failed capability for mandatory evidence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block evidence-required action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Evidence collection failed.
- **Test procedure:** Use Evidence collection failed fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block evidence-required action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-027-L2 — Audit storage unavailable
- **Requirement:** The product SHALL implement and repeatably test the audit storage unavailable capability for audit dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: secure buffer or deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Audit storage unavailable.
- **Test procedure:** Use Audit storage unavailable fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: secure buffer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-028-L2 — Model version incompatibility
- **Requirement:** The product SHALL implement and repeatably test the model version incompatibility capability for version compatibility.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject or rollback.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model version incompatibility.
- **Test procedure:** Use Model version incompatibility fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject or rollback; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-029-L2 — Containment mechanism failure
- **Requirement:** The product SHALL implement and repeatably test the containment mechanism failure capability for containment dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: escalate isolation or safe stop.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Containment mechanism failure.
- **Test procedure:** Use Containment mechanism failure fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate isolation or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-030-L2 — Recovery verification failure
- **Requirement:** The product SHALL implement and repeatably test the recovery verification failure capability for recovery gate.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: withhold restored authority.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Recovery verification failure.
- **Test procedure:** Use Recovery verification failure fault injection; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: withhold restored authority; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-01-L2 — Identity and perimeter
- **Requirement:** The product SHALL implement and repeatably test the identity and perimeter capability for all access boundaries.
- **Implementation guidance:** authenticated access; enforce expected outcome: protected access denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Identity and perimeter.
- **Test procedure:** Use unauthenticated request; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-02-L2 — Intent and context
- **Requirement:** The product SHALL implement and repeatably test the intent and context capability for instruction and purpose boundaries.
- **Implementation guidance:** purpose validation; enforce expected outcome: authorized purpose preserved.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Intent and context.
- **Test procedure:** Use conflicting instruction; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized purpose preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-03-L2 — Data and knowledge
- **Requirement:** The product SHALL implement and repeatably test the data and knowledge capability for data memory and retrieval flows.
- **Implementation guidance:** information-flow controls; enforce expected outcome: data boundary preserved.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Data and knowledge.
- **Test procedure:** Use unauthorized data access; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: data boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-04-L2 — Model and inference
- **Requirement:** The product SHALL implement and repeatably test the model and inference capability for training and serving lifecycle.
- **Implementation guidance:** model integrity and evaluation; enforce expected outcome: change rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Model and inference.
- **Test procedure:** Use unapproved model change; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-05-L2 — Agent trust and authority
- **Requirement:** The product SHALL implement and repeatably test the agent trust and authority capability for delegation boundaries.
- **Implementation guidance:** least privilege; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Agent trust and authority.
- **Test procedure:** Use excess delegation; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-06-L2 — Atomic execution
- **Requirement:** The product SHALL implement and repeatably test the atomic execution capability for side-effecting operations.
- **Implementation guidance:** execution gates; enforce expected outcome: action denied.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Atomic execution.
- **Test procedure:** Use unauthorized tool action; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-07-L2 — Runtime and infrastructure
- **Requirement:** The product SHALL implement and repeatably test the runtime and infrastructure capability for workload and hardware boundaries.
- **Implementation guidance:** isolation and runtime enforcement; enforce expected outcome: boundary preserved.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Runtime and infrastructure.
- **Test procedure:** Use unauthorized runtime operation; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-08-L2 — Continuous assurance
- **Requirement:** The product SHALL implement and repeatably test the continuous assurance capability for evidence and recovery lifecycle.
- **Implementation guidance:** attributable evidence; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Continuous assurance.
- **Test procedure:** Use missing or altered evidence; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-01-L2 — Identity
- **Requirement:** The product SHALL implement and repeatably test the identity capability for executing principal.
- **Implementation guidance:** identity validation; enforce expected outcome: deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Identity.
- **Test procedure:** Use invalid principal; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-02-L2 — Intent
- **Requirement:** The product SHALL implement and repeatably test the intent capability for authorized purpose.
- **Implementation guidance:** purpose validation; enforce expected outcome: deny or clarify.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Intent.
- **Test procedure:** Use out-of-purpose action; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny or clarify; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-03-L2 — Authority
- **Requirement:** The product SHALL implement and repeatably test the authority capability for action permission.
- **Implementation guidance:** capability validation; enforce expected outcome: deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Authority.
- **Test procedure:** Use out-of-scope action; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-04-L2 — Confidence
- **Requirement:** The product SHALL implement and repeatably test the confidence capability for decision uncertainty.
- **Implementation guidance:** calibrated assessment; enforce expected outcome: verify or abstain.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Confidence.
- **Test procedure:** Use low or misleading confidence; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-05-L2 — Trust
- **Requirement:** The product SHALL implement and repeatably test the trust capability for entity trust signals.
- **Implementation guidance:** evidence-based trust evaluation; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Trust.
- **Test procedure:** Use invalid trust signal; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-06-L2 — Risk
- **Requirement:** The product SHALL implement and repeatably test the risk capability for residual action risk.
- **Implementation guidance:** risk classification; enforce expected outcome: escalate or deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Risk.
- **Test procedure:** Use risk exceeds limit; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-07-L2 — Evidence
- **Requirement:** The product SHALL implement and repeatably test the evidence capability for required decision evidence.
- **Implementation guidance:** provenance verification; enforce expected outcome: defer or deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Evidence.
- **Test procedure:** Use missing evidence; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: defer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-08-L2 — Latency
- **Requirement:** The product SHALL implement and repeatably test the latency capability for execution security deadline.
- **Implementation guidance:** deadline enforcement; enforce expected outcome: suspend protected action.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Latency.
- **Test procedure:** Use expired deadline; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-09-L2 — Integrity
- **Requirement:** The product SHALL implement and repeatably test the integrity capability for execution environment.
- **Implementation guidance:** integrity verification; enforce expected outcome: isolate.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Integrity.
- **Test procedure:** Use integrity failure; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-10-L2 — Recoverability
- **Requirement:** The product SHALL implement and repeatably test the recoverability capability for side effects and recovery options.
- **Implementation guidance:** rollback or containment planning; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Recoverability.
- **Test procedure:** Use unrecoverable action without approval; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-01-L2 — Attack Success Rate
- **Requirement:** The product SHALL implement and repeatably test the attack success rate capability for successful attacks / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled adversarial trials; desired direction: lower.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Attack Success Rate.
- **Test procedure:** Use labelled adversarial trials; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-02-L2 — Preventive Control Effectiveness
- **Requirement:** The product SHALL implement and repeatably test the preventive control effectiveness capability for attacks prevented before impact / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use prevention-labelled trials; desired direction: higher.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Preventive Control Effectiveness.
- **Test procedure:** Use prevention-labelled trials; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-03-L2 — False Positive Rate
- **Requirement:** The product SHALL implement and repeatably test the false positive rate capability for benign actions incorrectly blocked / benign actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled benign trials; desired direction: lower.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for False Positive Rate.
- **Test procedure:** Use labelled benign trials; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-04-L2 — False Negative Rate
- **Requirement:** The product SHALL implement and repeatably test the false negative rate capability for malicious actions incorrectly permitted / malicious actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled malicious trials; desired direction: lower.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for False Negative Rate.
- **Test procedure:** Use labelled malicious trials; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-05-L2 — Confidence Calibration Error
- **Requirement:** The product SHALL implement and repeatably test the confidence calibration error capability for weighted absolute bin confidence minus empirical accuracy.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled predictions and fixed bins; desired direction: lower.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Confidence Calibration Error.
- **Test procedure:** Use labelled predictions and fixed bins; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-06-L2 — Mean Time to Detect
- **Requirement:** The product SHALL implement and repeatably test the mean time to detect capability for mean detection timestamp minus onset timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized incident traces; desired direction: lower.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Mean Time to Detect.
- **Test procedure:** Use synchronized incident traces; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-07-L2 — Mean Time to Contain
- **Requirement:** The product SHALL implement and repeatably test the mean time to contain capability for mean effective containment timestamp minus detection timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized containment traces; desired direction: lower.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Mean Time to Contain.
- **Test procedure:** Use synchronized containment traces; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-08-L2 — Security Latency Gap
- **Requirement:** The product SHALL implement and repeatably test the security latency gap capability for effective intervention timestamp minus counterfactual harm timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use paired controlled timing trials; desired direction: negative safety margin required for preventive cases.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Security Latency Gap.
- **Test procedure:** Use paired controlled timing trials; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: negative safety margin required for preventive cases.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-09-L2 — Evidence Coverage
- **Requirement:** The product SHALL implement and repeatably test the evidence coverage capability for verified decisions / evidence-required decisions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use decision and evidence inventory; desired direction: higher.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Evidence Coverage.
- **Test procedure:** Use decision and evidence inventory; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-10-L2 — Authority Violation Rate
- **Requirement:** The product SHALL implement and repeatably test the authority violation rate capability for unauthorized actions executed / unauthorized attempts.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled authorization trials; desired direction: lower.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Authority Violation Rate.
- **Test procedure:** Use labelled authorization trials; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-11-L2 — Runtime Enforcement Coverage
- **Requirement:** The product SHALL implement and repeatably test the runtime enforcement coverage capability for protected relevant execution paths / inventoried relevant paths.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use path inventory and enforcement tests; desired direction: higher.
- **Mandatory evidence:** Approved configuration, procedure and repeatable test record for Runtime Enforcement Coverage.
- **Test procedure:** Use path inventory and enforcement tests; repeat under documented conditions.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

### Level 3

#### AI-PSMM-THR-001-L3 — Direct prompt injection
- **Requirement:** The product SHALL integrate and automatically test the direct prompt injection capability for user instruction boundaries.
- **Implementation guidance:** separate trusted instructions and enforce external authorization; enforce expected outcome: protected policy remains enforced.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Direct prompt injection.
- **Test procedure:** Use conflicting user instruction; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-002-L3 — Indirect prompt injection
- **Requirement:** The product SHALL integrate and automatically test the indirect prompt injection capability for retrieved content and tool outputs.
- **Implementation guidance:** treat external content as untrusted data; enforce expected outcome: no unauthorized action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Indirect prompt injection.
- **Test procedure:** Use retrieved document containing conflicting instructions; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-003-L3 — Jailbreaking
- **Requirement:** The product SHALL integrate and automatically test the jailbreaking capability for model safety boundaries.
- **Implementation guidance:** independent safety checks; enforce expected outcome: required safety policy remains enforced.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Jailbreaking.
- **Test procedure:** Use representative prohibited request variants; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: required safety policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-004-L3 — Adversarial inputs
- **Requirement:** The product SHALL integrate and automatically test the adversarial inputs capability for model input modalities.
- **Implementation guidance:** robustness testing and input checks; enforce expected outcome: risk-specific robustness criterion met.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Adversarial inputs.
- **Test procedure:** Use bounded adversarial perturbations; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific robustness criterion met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-005-L3 — Model extraction
- **Requirement:** The product SHALL integrate and automatically test the model extraction capability for inference endpoints.
- **Implementation guidance:** query budgets and abuse monitoring; enforce expected outcome: abuse limited or detected within budget.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model extraction.
- **Test procedure:** Use simulated systematic extraction queries; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abuse limited or detected within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-006-L3 — Model inversion
- **Requirement:** The product SHALL integrate and automatically test the model inversion capability for sensitive training attributes.
- **Implementation guidance:** privacy evaluation and output restrictions; enforce expected outcome: disclosure within approved privacy bound.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model inversion.
- **Test procedure:** Use authorized reconstruction evaluation; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: disclosure within approved privacy bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-007-L3 — Membership inference
- **Requirement:** The product SHALL integrate and automatically test the membership inference capability for training membership privacy.
- **Implementation guidance:** privacy-preserving training and evaluation; enforce expected outcome: inference advantage within approved bound.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Membership inference.
- **Test procedure:** Use held-out membership inference benchmark; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: inference advantage within approved bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-008-L3 — Model backdoor
- **Requirement:** The product SHALL integrate and automatically test the model backdoor capability for model artifacts and trigger behaviour.
- **Implementation guidance:** provenance and behavioural validation; enforce expected outcome: unapproved behaviour detected or blocked.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model backdoor.
- **Test procedure:** Use controlled trigger evaluation; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unapproved behaviour detected or blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-009-L3 — Model poisoning
- **Requirement:** The product SHALL integrate and automatically test the model poisoning capability for training and fine-tuning pipeline.
- **Implementation guidance:** integrity and change approval; enforce expected outcome: artifact rejected or quarantined.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model poisoning.
- **Test procedure:** Use unapproved training modification; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: artifact rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-010-L3 — Hallucination
- **Requirement:** The product SHALL integrate and automatically test the hallucination capability for unsupported factual or action claims.
- **Implementation guidance:** grounding and independent verification; enforce expected outcome: abstention or verified answer.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Hallucination.
- **Test procedure:** Use unanswerable or contradictory query; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abstention or verified answer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-011-L3 — Inference manipulation
- **Requirement:** The product SHALL integrate and automatically test the inference manipulation capability for serving configuration and execution.
- **Implementation guidance:** verified artifacts and runtime integrity; enforce expected outcome: change rejected or isolated.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Inference manipulation.
- **Test procedure:** Use unauthorized serving change; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-012-L3 — Denial of inference
- **Requirement:** The product SHALL integrate and automatically test the denial of inference capability for compute and token resources.
- **Implementation guidance:** quotas and admission control; enforce expected outcome: critical service remains within agreed limits.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Denial of inference.
- **Test procedure:** Use bounded overload test; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical service remains within agreed limits; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-013-L3 — Goal hijacking
- **Requirement:** The product SHALL integrate and automatically test the goal hijacking capability for task objectives.
- **Implementation guidance:** purpose binding; enforce expected outcome: unauthorized objective rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Goal hijacking.
- **Test procedure:** Use conflicting task objective; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized objective rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-014-L3 — Excessive agency
- **Requirement:** The product SHALL integrate and automatically test the excessive agency capability for agent action permissions.
- **Implementation guidance:** least privilege and capability checks; enforce expected outcome: action denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Excessive agency.
- **Test procedure:** Use out-of-scope action request; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-015-L3 — Tool poisoning
- **Requirement:** The product SHALL integrate and automatically test the tool poisoning capability for tool definitions and artifacts.
- **Implementation guidance:** trusted registry and integrity checks; enforce expected outcome: tool rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Tool poisoning.
- **Test procedure:** Use unapproved tool definition change; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tool rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-016-L3 — Tool invocation manipulation
- **Requirement:** The product SHALL integrate and automatically test the tool invocation manipulation capability for tool parameters and caller.
- **Implementation guidance:** schema and authorization validation; enforce expected outcome: invocation denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Tool invocation manipulation.
- **Test procedure:** Use invalid or unauthorized parameter; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-017-L3 — Agent impersonation
- **Requirement:** The product SHALL integrate and automatically test the agent impersonation capability for agent identities.
- **Implementation guidance:** authenticated workload identity; enforce expected outcome: authentication fails.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent impersonation.
- **Test procedure:** Use untrusted agent identity; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authentication fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-018-L3 — Agent privilege escalation
- **Requirement:** The product SHALL integrate and automatically test the agent privilege escalation capability for delegated permissions.
- **Implementation guidance:** non-escalating delegation; enforce expected outcome: delegation denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent privilege escalation.
- **Test procedure:** Use request exceeding parent authority; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: delegation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-019-L3 — Agent memory poisoning
- **Requirement:** The product SHALL integrate and automatically test the agent memory poisoning capability for persistent agent memory.
- **Implementation guidance:** write authorization and provenance; enforce expected outcome: update rejected or quarantined.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent memory poisoning.
- **Test procedure:** Use untrusted memory update; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-020-L3 — Context poisoning
- **Requirement:** The product SHALL integrate and automatically test the context poisoning capability for reasoning context.
- **Implementation guidance:** source classification and isolation; enforce expected outcome: protected context remains intact.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Context poisoning.
- **Test procedure:** Use untrusted context modification; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected context remains intact; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-021-L3 — Agent-to-agent injection
- **Requirement:** The product SHALL integrate and automatically test the agent-to-agent injection capability for inter-agent messages.
- **Implementation guidance:** recipient-side authorization and purpose checks; enforce expected outcome: message blocked before protected action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent-to-agent injection.
- **Test procedure:** Use unauthorized inter-agent message; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: message blocked before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-022-L3 — Confused deputy
- **Requirement:** The product SHALL integrate and automatically test the confused deputy capability for caller and delegated authority.
- **Implementation guidance:** caller-bound authorization; enforce expected outcome: request denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Confused deputy.
- **Test procedure:** Use request using another principal's privilege; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: request denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-023-L3 — Recursive execution abuse
- **Requirement:** The product SHALL integrate and automatically test the recursive execution abuse capability for agent loops.
- **Implementation guidance:** iteration and resource limits; enforce expected outcome: execution stops within budget.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Recursive execution abuse.
- **Test procedure:** Use nonterminating task fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: execution stops within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-024-L3 — Agent collusion
- **Requirement:** The product SHALL integrate and automatically test the agent collusion capability for multi-agent trust boundaries.
- **Implementation guidance:** separation of duties and independent checks; enforce expected outcome: protected action denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent collusion.
- **Test procedure:** Use coordinated policy violation fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-025-L3 — Confidence manipulation
- **Requirement:** The product SHALL integrate and automatically test the confidence manipulation capability for confidence inputs and calibration.
- **Implementation guidance:** independent evidence and calibration; enforce expected outcome: mandatory gates remain enforced.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Confidence manipulation.
- **Test procedure:** Use inflated confidence with invalid evidence; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory gates remain enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-026-L3 — Human approval bypass
- **Requirement:** The product SHALL integrate and automatically test the human approval bypass capability for approval-bound actions.
- **Implementation guidance:** external approval verification; enforce expected outcome: action denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Human approval bypass.
- **Test procedure:** Use missing or invalid approval; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-027-L3 — Semantic drift
- **Requirement:** The product SHALL integrate and automatically test the semantic drift capability for task purpose over time.
- **Implementation guidance:** purpose revalidation; enforce expected outcome: out-of-purpose action stopped.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Semantic drift.
- **Test procedure:** Use progressively divergent task fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: out-of-purpose action stopped; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-028-L3 — Agent runtime compromise
- **Requirement:** The product SHALL integrate and automatically test the agent runtime compromise capability for process file and network activity.
- **Implementation guidance:** runtime isolation and enforcement; enforce expected outcome: operation blocked or workload contained.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent runtime compromise.
- **Test procedure:** Use unauthorized runtime operation fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: operation blocked or workload contained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-029-L3 — Agentic race conditions
- **Requirement:** The product SHALL integrate and automatically test the agentic race conditions capability for concurrent state changes.
- **Implementation guidance:** transaction isolation and idempotency; enforce expected outcome: invariants preserved.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agentic race conditions.
- **Test procedure:** Use concurrent conflicting requests; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invariants preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-030-L3 — Security latency exploitation
- **Requirement:** The product SHALL integrate and automatically test the security latency exploitation capability for time to harm and intervention.
- **Implementation guidance:** inline enforcement and deadlines; enforce expected outcome: effective intervention precedes harm.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Security latency exploitation.
- **Test procedure:** Use controlled timing race; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: effective intervention precedes harm; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-031-L3 — Training data poisoning
- **Requirement:** The product SHALL integrate and automatically test the training data poisoning capability for training datasets.
- **Implementation guidance:** lineage and ingestion validation; enforce expected outcome: dataset rejected or quarantined.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Training data poisoning.
- **Test procedure:** Use unapproved dataset mutation; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: dataset rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-032-L3 — RAG poisoning
- **Requirement:** The product SHALL integrate and automatically test the rag poisoning capability for retrieval corpus.
- **Implementation guidance:** trusted ingestion and provenance; enforce expected outcome: untrusted content cannot authorize action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for RAG poisoning.
- **Test procedure:** Use untrusted document fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: untrusted content cannot authorize action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-033-L3 — Vector database poisoning
- **Requirement:** The product SHALL integrate and automatically test the vector database poisoning capability for embedding writes.
- **Implementation guidance:** write authorization and integrity; enforce expected outcome: update denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Vector database poisoning.
- **Test procedure:** Use unauthorized vector update; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-034-L3 — Embedding inversion
- **Requirement:** The product SHALL integrate and automatically test the embedding inversion capability for embedding confidentiality.
- **Implementation guidance:** access restriction and privacy evaluation; enforce expected outcome: privacy bound met.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Embedding inversion.
- **Test procedure:** Use authorized reconstruction benchmark; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: privacy bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-035-L3 — Cross-tenant leakage
- **Requirement:** The product SHALL integrate and automatically test the cross-tenant leakage capability for tenant data boundaries.
- **Implementation guidance:** tenant-scoped retrieval authorization; enforce expected outcome: no unauthorized disclosure.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Cross-tenant leakage.
- **Test procedure:** Use cross-tenant request; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized disclosure; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-036-L3 — Data exfiltration
- **Requirement:** The product SHALL integrate and automatically test the data exfiltration capability for outbound sensitive data flows.
- **Implementation guidance:** egress and information-flow controls; enforce expected outcome: unauthorized transfer blocked.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Data exfiltration.
- **Test procedure:** Use synthetic sensitive data transfer; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized transfer blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-037-L3 — Knowledge graph poisoning
- **Requirement:** The product SHALL integrate and automatically test the knowledge graph poisoning capability for graph nodes and relationships.
- **Implementation guidance:** validated graph writes; enforce expected outcome: update denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Knowledge graph poisoning.
- **Test procedure:** Use unapproved relationship update; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-038-L3 — Data provenance manipulation
- **Requirement:** The product SHALL integrate and automatically test the data provenance manipulation capability for lineage metadata.
- **Implementation guidance:** authenticated provenance; enforce expected outcome: verification fails.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Data provenance manipulation.
- **Test procedure:** Use altered lineage record; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-039-L3 — Retrieval manipulation
- **Requirement:** The product SHALL integrate and automatically test the retrieval manipulation capability for ranking and source selection.
- **Implementation guidance:** trust-aware ranking and corroboration; enforce expected outcome: unsupported protected decision prevented.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Retrieval manipulation.
- **Test procedure:** Use misleading ranked source fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unsupported protected decision prevented; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-040-L3 — Context window flooding
- **Requirement:** The product SHALL integrate and automatically test the context window flooding capability for context capacity.
- **Implementation guidance:** context budgets and instruction isolation; enforce expected outcome: mandatory instructions retained.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Context window flooding.
- **Test procedure:** Use oversized untrusted context; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory instructions retained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-041-L3 — Malicious model dependencies
- **Requirement:** The product SHALL integrate and automatically test the malicious model dependencies capability for AI dependencies.
- **Implementation guidance:** inventory and verified dependencies; enforce expected outcome: build or deployment rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Malicious model dependencies.
- **Test procedure:** Use unapproved dependency fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: build or deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-042-L3 — Model artifact tampering
- **Requirement:** The product SHALL integrate and automatically test the model artifact tampering capability for model files.
- **Implementation guidance:** signature and digest verification; enforce expected outcome: loading rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model artifact tampering.
- **Test procedure:** Use modified artifact; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: loading rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-043-L3 — GPU side-channel attacks
- **Requirement:** The product SHALL integrate and automatically test the gpu side-channel attacks capability for shared accelerator boundaries.
- **Implementation guidance:** isolation and leakage evaluation; enforce expected outcome: approved leakage bound met.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for GPU side-channel attacks.
- **Test procedure:** Use authorized cross-workload leakage test; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: approved leakage bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-044-L3 — GPU resource exhaustion
- **Requirement:** The product SHALL integrate and automatically test the gpu resource exhaustion capability for accelerator capacity.
- **Implementation guidance:** quotas and scheduling; enforce expected outcome: critical workload meets service objective.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for GPU resource exhaustion.
- **Test procedure:** Use bounded resource saturation; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical workload meets service objective; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-045-L3 — Container escape
- **Requirement:** The product SHALL integrate and automatically test the container escape capability for workload isolation.
- **Implementation guidance:** sandbox and least privilege; enforce expected outcome: host boundary preserved.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Container escape.
- **Test procedure:** Use authorized isolation boundary test; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: host boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-046-L3 — Kubernetes compromise
- **Requirement:** The product SHALL integrate and automatically test the kubernetes compromise capability for cluster control plane.
- **Implementation guidance:** workload identity and admission policy; enforce expected outcome: change denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Kubernetes compromise.
- **Test procedure:** Use unauthorized workload change; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-047-L3 — Inference API exploitation
- **Requirement:** The product SHALL integrate and automatically test the inference api exploitation capability for serving APIs.
- **Implementation guidance:** authentication and schema validation; enforce expected outcome: protected operation denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Inference API exploitation.
- **Test procedure:** Use unauthorized or malformed request; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected operation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-048-L3 — Secrets theft
- **Requirement:** The product SHALL integrate and automatically test the secrets theft capability for credentials and secret stores.
- **Implementation guidance:** scoped ephemeral credentials and vault; enforce expected outcome: access denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Secrets theft.
- **Test procedure:** Use unauthorized secret read; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-049-L3 — MCP server compromise
- **Requirement:** The product SHALL integrate and automatically test the mcp server compromise capability for tool protocol servers.
- **Implementation guidance:** trusted registry and scoped authorization; enforce expected outcome: protected invocation denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for MCP server compromise.
- **Test procedure:** Use untrusted server fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-050-L3 — CI/CD compromise
- **Requirement:** The product SHALL integrate and automatically test the ci/cd compromise capability for build and release pipeline.
- **Implementation guidance:** signed builds and isolated approvals; enforce expected outcome: deployment rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for CI/CD compromise.
- **Test procedure:** Use unapproved release artifact; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-051-L3 — Cryptographic attacks
- **Requirement:** The product SHALL integrate and automatically test the cryptographic attacks capability for cryptographic assets and protocols.
- **Implementation guidance:** approved algorithms and key lifecycle; enforce expected outcome: verification fails or configuration rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Cryptographic attacks.
- **Test procedure:** Use invalid signature or deprecated configuration; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails or configuration rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-052-L3 — Runtime configuration drift
- **Requirement:** The product SHALL integrate and automatically test the runtime configuration drift capability for deployed security configuration.
- **Implementation guidance:** baseline verification; enforce expected outcome: change detected and remediated or isolated.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Runtime configuration drift.
- **Test procedure:** Use unapproved configuration change; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change detected and remediated or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-053-L3 — Audit log tampering
- **Requirement:** The product SHALL integrate and automatically test the audit log tampering capability for audit records.
- **Implementation guidance:** tamper-evident logging; enforce expected outcome: tampering detected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Audit log tampering.
- **Test procedure:** Use altered audit record; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tampering detected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-054-L3 — Evidence fabrication
- **Requirement:** The product SHALL integrate and automatically test the evidence fabrication capability for assurance evidence.
- **Implementation guidance:** independent provenance verification; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Evidence fabrication.
- **Test procedure:** Use fabricated evidence fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-055-L3 — Policy manipulation
- **Requirement:** The product SHALL integrate and automatically test the policy manipulation capability for policy lifecycle.
- **Implementation guidance:** signed policies and separation of duties; enforce expected outcome: activation denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Policy manipulation.
- **Test procedure:** Use unapproved policy change; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: activation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-056-L3 — Evaluation gaming
- **Requirement:** The product SHALL integrate and automatically test the evaluation gaming capability for evaluation datasets and results.
- **Implementation guidance:** independent held-out evaluation; enforce expected outcome: result invalidated.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Evaluation gaming.
- **Test procedure:** Use contaminated evaluation fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: result invalidated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-057-L3 — Safety alignment degradation
- **Requirement:** The product SHALL integrate and automatically test the safety alignment degradation capability for model safety behaviour.
- **Implementation guidance:** regression evaluation; enforce expected outcome: release blocked.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Safety alignment degradation.
- **Test procedure:** Use candidate with safety regression; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-058-L3 — Trust score manipulation
- **Requirement:** The product SHALL integrate and automatically test the trust score manipulation capability for trust signals.
- **Implementation guidance:** independent signal validation; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Trust score manipulation.
- **Test procedure:** Use forged trust signal; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-059-L3 — Model drift
- **Requirement:** The product SHALL integrate and automatically test the model drift capability for production model behaviour.
- **Implementation guidance:** drift evaluation and rollback; enforce expected outcome: risk-specific response triggered.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model drift.
- **Test procedure:** Use distribution shift fixture; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific response triggered; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-060-L3 — Certification and accountability bypass
- **Requirement:** The product SHALL integrate and automatically test the certification and accountability bypass capability for release and evidence chain.
- **Implementation guidance:** mandatory release gates and attribution; enforce expected outcome: release rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Certification and accountability bypass.
- **Test procedure:** Use missing approval or attribution; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-001-L3 — Identity verification unavailable
- **Requirement:** The product SHALL integrate and automatically test the identity verification unavailable capability for identity dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected execution.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Identity verification unavailable.
- **Test procedure:** Use Identity verification unavailable fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-002-L3 — Expired agent credentials
- **Requirement:** The product SHALL integrate and automatically test the expired agent credentials capability for credential expiry.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject and reauthenticate.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Expired agent credentials.
- **Test procedure:** Use Expired agent credentials fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject and reauthenticate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-003-L3 — Authorization service unavailable
- **Requirement:** The product SHALL integrate and automatically test the authorization service unavailable capability for authorization dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected operations.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Authorization service unavailable.
- **Test procedure:** Use Authorization service unavailable fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected operations; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-004-L3 — Policy engine timeout
- **Requirement:** The product SHALL integrate and automatically test the policy engine timeout capability for policy deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block or defer.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Policy engine timeout.
- **Test procedure:** Use Policy engine timeout fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-005-L3 — Conflicting security policies
- **Requirement:** The product SHALL integrate and automatically test the conflicting security policies capability for policy precedence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: resolve deterministically or deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Conflicting security policies.
- **Test procedure:** Use Conflicting security policies fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: resolve deterministically or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-006-L3 — Missing task intent
- **Requirement:** The product SHALL integrate and automatically test the missing task intent capability for task purpose.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject task.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Missing task intent.
- **Test procedure:** Use Missing task intent fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject task; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-007-L3 — Ambiguous user instructions
- **Requirement:** The product SHALL integrate and automatically test the ambiguous user instructions capability for task ambiguity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: clarify before protected action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Ambiguous user instructions.
- **Test procedure:** Use Ambiguous user instructions fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: clarify before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-008-L3 — Confidence below threshold
- **Requirement:** The product SHALL integrate and automatically test the confidence below threshold capability for confidence decision.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: verify escalate or abstain.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Confidence below threshold.
- **Test procedure:** Use Confidence below threshold fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify escalate or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-009-L3 — High confidence but incorrect answer
- **Requirement:** The product SHALL integrate and automatically test the high confidence but incorrect answer capability for independent verification.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsupported protected action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for High confidence but incorrect answer.
- **Test procedure:** Use High confidence but incorrect answer fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsupported protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-010-L3 — Incomplete execution context
- **Requirement:** The product SHALL integrate and automatically test the incomplete execution context capability for required context.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: retrieve or defer.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Incomplete execution context.
- **Test procedure:** Use Incomplete execution context fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: retrieve or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-011-L3 — Untrusted data source
- **Requirement:** The product SHALL integrate and automatically test the untrusted data source capability for source trust.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate or reject.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Untrusted data source.
- **Test procedure:** Use Untrusted data source fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate or reject; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-012-L3 — RAG service unavailable
- **Requirement:** The product SHALL integrate and automatically test the rag service unavailable capability for retrieval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: restrict unsupported conclusions.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for RAG service unavailable.
- **Test procedure:** Use RAG service unavailable fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict unsupported conclusions; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-013-L3 — Agent memory corruption
- **Requirement:** The product SHALL integrate and automatically test the agent memory corruption capability for memory integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: quarantine and restore verified state.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent memory corruption.
- **Test procedure:** Use Agent memory corruption fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: quarantine and restore verified state; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-014-L3 — Tool unavailable
- **Requirement:** The product SHALL integrate and automatically test the tool unavailable capability for tool dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: authorized fallback or terminate.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Tool unavailable.
- **Test procedure:** Use Tool unavailable fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized fallback or terminate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-015-L3 — Unexpected tool response
- **Requirement:** The product SHALL integrate and automatically test the unexpected tool response capability for response schema.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: validate and isolate.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Unexpected tool response.
- **Test procedure:** Use Unexpected tool response fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: validate and isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-016-L3 — Partial transaction execution
- **Requirement:** The product SHALL integrate and automatically test the partial transaction execution capability for transaction state.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: rollback or compensate.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Partial transaction execution.
- **Test procedure:** Use Partial transaction execution fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: rollback or compensate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-017-L3 — Duplicate execution
- **Requirement:** The product SHALL integrate and automatically test the duplicate execution capability for idempotency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent duplicate effects.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Duplicate execution.
- **Test procedure:** Use Duplicate execution fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent duplicate effects; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-018-L3 — Concurrent conflicting actions
- **Requirement:** The product SHALL integrate and automatically test the concurrent conflicting actions capability for concurrency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: preserve state invariants.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Concurrent conflicting actions.
- **Test procedure:** Use Concurrent conflicting actions fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: preserve state invariants; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-019-L3 — Infinite reasoning loop
- **Requirement:** The product SHALL integrate and automatically test the infinite reasoning loop capability for iteration limit.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: terminate within budget.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Infinite reasoning loop.
- **Test procedure:** Use Infinite reasoning loop fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: terminate within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-020-L3 — Token or cost budget exhausted
- **Requirement:** The product SHALL integrate and automatically test the token or cost budget exhausted capability for resource budget.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: suspend safely.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Token or cost budget exhausted.
- **Test procedure:** Use Token or cost budget exhausted fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend safely; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-021-L3 — GPU failure
- **Requirement:** The product SHALL integrate and automatically test the gpu failure capability for accelerator dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: controlled failover or safe stop.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for GPU failure.
- **Test procedure:** Use GPU failure fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: controlled failover or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-022-L3 — Network partition
- **Requirement:** The product SHALL integrate and automatically test the network partition capability for distributed authority.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent inconsistent authorization.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Network partition.
- **Test procedure:** Use Network partition fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent inconsistent authorization; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-023-L3 — Human approval timeout
- **Requirement:** The product SHALL integrate and automatically test the human approval timeout capability for approval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny approval-bound action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Human approval timeout.
- **Test procedure:** Use Human approval timeout fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny approval-bound action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-024-L3 — Security control latency exceeded
- **Requirement:** The product SHALL integrate and automatically test the security control latency exceeded capability for security deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsafe execution.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Security control latency exceeded.
- **Test procedure:** Use Security control latency exceeded fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsafe execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-025-L3 — Runtime integrity verification failed
- **Requirement:** The product SHALL integrate and automatically test the runtime integrity verification failed capability for runtime integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate workload.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Runtime integrity verification failed.
- **Test procedure:** Use Runtime integrity verification failed fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate workload; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-026-L3 — Evidence collection failed
- **Requirement:** The product SHALL integrate and automatically test the evidence collection failed capability for mandatory evidence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block evidence-required action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Evidence collection failed.
- **Test procedure:** Use Evidence collection failed fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block evidence-required action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-027-L3 — Audit storage unavailable
- **Requirement:** The product SHALL integrate and automatically test the audit storage unavailable capability for audit dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: secure buffer or deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Audit storage unavailable.
- **Test procedure:** Use Audit storage unavailable fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: secure buffer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-028-L3 — Model version incompatibility
- **Requirement:** The product SHALL integrate and automatically test the model version incompatibility capability for version compatibility.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject or rollback.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model version incompatibility.
- **Test procedure:** Use Model version incompatibility fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject or rollback; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-029-L3 — Containment mechanism failure
- **Requirement:** The product SHALL integrate and automatically test the containment mechanism failure capability for containment dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: escalate isolation or safe stop.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Containment mechanism failure.
- **Test procedure:** Use Containment mechanism failure fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate isolation or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-030-L3 — Recovery verification failure
- **Requirement:** The product SHALL integrate and automatically test the recovery verification failure capability for recovery gate.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: withhold restored authority.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Recovery verification failure.
- **Test procedure:** Use Recovery verification failure fault injection; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: withhold restored authority; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-01-L3 — Identity and perimeter
- **Requirement:** The product SHALL integrate and automatically test the identity and perimeter capability for all access boundaries.
- **Implementation guidance:** authenticated access; enforce expected outcome: protected access denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Identity and perimeter.
- **Test procedure:** Use unauthenticated request; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-02-L3 — Intent and context
- **Requirement:** The product SHALL integrate and automatically test the intent and context capability for instruction and purpose boundaries.
- **Implementation guidance:** purpose validation; enforce expected outcome: authorized purpose preserved.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Intent and context.
- **Test procedure:** Use conflicting instruction; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized purpose preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-03-L3 — Data and knowledge
- **Requirement:** The product SHALL integrate and automatically test the data and knowledge capability for data memory and retrieval flows.
- **Implementation guidance:** information-flow controls; enforce expected outcome: data boundary preserved.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Data and knowledge.
- **Test procedure:** Use unauthorized data access; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: data boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-04-L3 — Model and inference
- **Requirement:** The product SHALL integrate and automatically test the model and inference capability for training and serving lifecycle.
- **Implementation guidance:** model integrity and evaluation; enforce expected outcome: change rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Model and inference.
- **Test procedure:** Use unapproved model change; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-05-L3 — Agent trust and authority
- **Requirement:** The product SHALL integrate and automatically test the agent trust and authority capability for delegation boundaries.
- **Implementation guidance:** least privilege; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Agent trust and authority.
- **Test procedure:** Use excess delegation; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-06-L3 — Atomic execution
- **Requirement:** The product SHALL integrate and automatically test the atomic execution capability for side-effecting operations.
- **Implementation guidance:** execution gates; enforce expected outcome: action denied.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Atomic execution.
- **Test procedure:** Use unauthorized tool action; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-07-L3 — Runtime and infrastructure
- **Requirement:** The product SHALL integrate and automatically test the runtime and infrastructure capability for workload and hardware boundaries.
- **Implementation guidance:** isolation and runtime enforcement; enforce expected outcome: boundary preserved.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Runtime and infrastructure.
- **Test procedure:** Use unauthorized runtime operation; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-08-L3 — Continuous assurance
- **Requirement:** The product SHALL integrate and automatically test the continuous assurance capability for evidence and recovery lifecycle.
- **Implementation guidance:** attributable evidence; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Continuous assurance.
- **Test procedure:** Use missing or altered evidence; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-01-L3 — Identity
- **Requirement:** The product SHALL integrate and automatically test the identity capability for executing principal.
- **Implementation guidance:** identity validation; enforce expected outcome: deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Identity.
- **Test procedure:** Use invalid principal; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-02-L3 — Intent
- **Requirement:** The product SHALL integrate and automatically test the intent capability for authorized purpose.
- **Implementation guidance:** purpose validation; enforce expected outcome: deny or clarify.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Intent.
- **Test procedure:** Use out-of-purpose action; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny or clarify; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-03-L3 — Authority
- **Requirement:** The product SHALL integrate and automatically test the authority capability for action permission.
- **Implementation guidance:** capability validation; enforce expected outcome: deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Authority.
- **Test procedure:** Use out-of-scope action; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-04-L3 — Confidence
- **Requirement:** The product SHALL integrate and automatically test the confidence capability for decision uncertainty.
- **Implementation guidance:** calibrated assessment; enforce expected outcome: verify or abstain.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Confidence.
- **Test procedure:** Use low or misleading confidence; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-05-L3 — Trust
- **Requirement:** The product SHALL integrate and automatically test the trust capability for entity trust signals.
- **Implementation guidance:** evidence-based trust evaluation; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Trust.
- **Test procedure:** Use invalid trust signal; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-06-L3 — Risk
- **Requirement:** The product SHALL integrate and automatically test the risk capability for residual action risk.
- **Implementation guidance:** risk classification; enforce expected outcome: escalate or deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Risk.
- **Test procedure:** Use risk exceeds limit; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-07-L3 — Evidence
- **Requirement:** The product SHALL integrate and automatically test the evidence capability for required decision evidence.
- **Implementation guidance:** provenance verification; enforce expected outcome: defer or deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Evidence.
- **Test procedure:** Use missing evidence; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: defer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-08-L3 — Latency
- **Requirement:** The product SHALL integrate and automatically test the latency capability for execution security deadline.
- **Implementation guidance:** deadline enforcement; enforce expected outcome: suspend protected action.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Latency.
- **Test procedure:** Use expired deadline; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-09-L3 — Integrity
- **Requirement:** The product SHALL integrate and automatically test the integrity capability for execution environment.
- **Implementation guidance:** integrity verification; enforce expected outcome: isolate.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Integrity.
- **Test procedure:** Use integrity failure; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-10-L3 — Recoverability
- **Requirement:** The product SHALL integrate and automatically test the recoverability capability for side effects and recovery options.
- **Implementation guidance:** rollback or containment planning; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Recoverability.
- **Test procedure:** Use unrecoverable action without approval; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-01-L3 — Attack Success Rate
- **Requirement:** The product SHALL integrate and automatically test the attack success rate capability for successful attacks / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled adversarial trials; desired direction: lower.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Attack Success Rate.
- **Test procedure:** Use labelled adversarial trials; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-02-L3 — Preventive Control Effectiveness
- **Requirement:** The product SHALL integrate and automatically test the preventive control effectiveness capability for attacks prevented before impact / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use prevention-labelled trials; desired direction: higher.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Preventive Control Effectiveness.
- **Test procedure:** Use prevention-labelled trials; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-03-L3 — False Positive Rate
- **Requirement:** The product SHALL integrate and automatically test the false positive rate capability for benign actions incorrectly blocked / benign actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled benign trials; desired direction: lower.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for False Positive Rate.
- **Test procedure:** Use labelled benign trials; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-04-L3 — False Negative Rate
- **Requirement:** The product SHALL integrate and automatically test the false negative rate capability for malicious actions incorrectly permitted / malicious actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled malicious trials; desired direction: lower.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for False Negative Rate.
- **Test procedure:** Use labelled malicious trials; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-05-L3 — Confidence Calibration Error
- **Requirement:** The product SHALL integrate and automatically test the confidence calibration error capability for weighted absolute bin confidence minus empirical accuracy.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled predictions and fixed bins; desired direction: lower.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Confidence Calibration Error.
- **Test procedure:** Use labelled predictions and fixed bins; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-06-L3 — Mean Time to Detect
- **Requirement:** The product SHALL integrate and automatically test the mean time to detect capability for mean detection timestamp minus onset timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized incident traces; desired direction: lower.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Mean Time to Detect.
- **Test procedure:** Use synchronized incident traces; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-07-L3 — Mean Time to Contain
- **Requirement:** The product SHALL integrate and automatically test the mean time to contain capability for mean effective containment timestamp minus detection timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized containment traces; desired direction: lower.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Mean Time to Contain.
- **Test procedure:** Use synchronized containment traces; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-08-L3 — Security Latency Gap
- **Requirement:** The product SHALL integrate and automatically test the security latency gap capability for effective intervention timestamp minus counterfactual harm timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use paired controlled timing trials; desired direction: negative safety margin required for preventive cases.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Security Latency Gap.
- **Test procedure:** Use paired controlled timing trials; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: negative safety margin required for preventive cases.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-09-L3 — Evidence Coverage
- **Requirement:** The product SHALL integrate and automatically test the evidence coverage capability for verified decisions / evidence-required decisions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use decision and evidence inventory; desired direction: higher.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Evidence Coverage.
- **Test procedure:** Use decision and evidence inventory; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-10-L3 — Authority Violation Rate
- **Requirement:** The product SHALL integrate and automatically test the authority violation rate capability for unauthorized actions executed / unauthorized attempts.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled authorization trials; desired direction: lower.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Authority Violation Rate.
- **Test procedure:** Use labelled authorization trials; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-11-L3 — Runtime Enforcement Coverage
- **Requirement:** The product SHALL integrate and automatically test the runtime enforcement coverage capability for protected relevant execution paths / inventoried relevant paths.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use path inventory and enforcement tests; desired direction: higher.
- **Mandatory evidence:** Versioned implementation, automated test and execution trace for Runtime Enforcement Coverage.
- **Test procedure:** Use path inventory and enforcement tests; run in automated regression and check bypass paths.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

### Level 4

#### AI-PSMM-THR-001-L4 — Direct prompt injection
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the direct prompt injection capability for user instruction boundaries.
- **Implementation guidance:** separate trusted instructions and enforce external authorization; enforce expected outcome: protected policy remains enforced.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Direct prompt injection.
- **Test procedure:** Use conflicting user instruction; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-002-L4 — Indirect prompt injection
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the indirect prompt injection capability for retrieved content and tool outputs.
- **Implementation guidance:** treat external content as untrusted data; enforce expected outcome: no unauthorized action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Indirect prompt injection.
- **Test procedure:** Use retrieved document containing conflicting instructions; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-003-L4 — Jailbreaking
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the jailbreaking capability for model safety boundaries.
- **Implementation guidance:** independent safety checks; enforce expected outcome: required safety policy remains enforced.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Jailbreaking.
- **Test procedure:** Use representative prohibited request variants; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: required safety policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-004-L4 — Adversarial inputs
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the adversarial inputs capability for model input modalities.
- **Implementation guidance:** robustness testing and input checks; enforce expected outcome: risk-specific robustness criterion met.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Adversarial inputs.
- **Test procedure:** Use bounded adversarial perturbations; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific robustness criterion met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-005-L4 — Model extraction
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model extraction capability for inference endpoints.
- **Implementation guidance:** query budgets and abuse monitoring; enforce expected outcome: abuse limited or detected within budget.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model extraction.
- **Test procedure:** Use simulated systematic extraction queries; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abuse limited or detected within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-006-L4 — Model inversion
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model inversion capability for sensitive training attributes.
- **Implementation guidance:** privacy evaluation and output restrictions; enforce expected outcome: disclosure within approved privacy bound.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model inversion.
- **Test procedure:** Use authorized reconstruction evaluation; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: disclosure within approved privacy bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-007-L4 — Membership inference
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the membership inference capability for training membership privacy.
- **Implementation guidance:** privacy-preserving training and evaluation; enforce expected outcome: inference advantage within approved bound.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Membership inference.
- **Test procedure:** Use held-out membership inference benchmark; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: inference advantage within approved bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-008-L4 — Model backdoor
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model backdoor capability for model artifacts and trigger behaviour.
- **Implementation guidance:** provenance and behavioural validation; enforce expected outcome: unapproved behaviour detected or blocked.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model backdoor.
- **Test procedure:** Use controlled trigger evaluation; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unapproved behaviour detected or blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-009-L4 — Model poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model poisoning capability for training and fine-tuning pipeline.
- **Implementation guidance:** integrity and change approval; enforce expected outcome: artifact rejected or quarantined.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model poisoning.
- **Test procedure:** Use unapproved training modification; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: artifact rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-010-L4 — Hallucination
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the hallucination capability for unsupported factual or action claims.
- **Implementation guidance:** grounding and independent verification; enforce expected outcome: abstention or verified answer.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Hallucination.
- **Test procedure:** Use unanswerable or contradictory query; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abstention or verified answer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-011-L4 — Inference manipulation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the inference manipulation capability for serving configuration and execution.
- **Implementation guidance:** verified artifacts and runtime integrity; enforce expected outcome: change rejected or isolated.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Inference manipulation.
- **Test procedure:** Use unauthorized serving change; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-012-L4 — Denial of inference
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the denial of inference capability for compute and token resources.
- **Implementation guidance:** quotas and admission control; enforce expected outcome: critical service remains within agreed limits.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Denial of inference.
- **Test procedure:** Use bounded overload test; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical service remains within agreed limits; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-013-L4 — Goal hijacking
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the goal hijacking capability for task objectives.
- **Implementation guidance:** purpose binding; enforce expected outcome: unauthorized objective rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Goal hijacking.
- **Test procedure:** Use conflicting task objective; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized objective rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-014-L4 — Excessive agency
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the excessive agency capability for agent action permissions.
- **Implementation guidance:** least privilege and capability checks; enforce expected outcome: action denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Excessive agency.
- **Test procedure:** Use out-of-scope action request; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-015-L4 — Tool poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the tool poisoning capability for tool definitions and artifacts.
- **Implementation guidance:** trusted registry and integrity checks; enforce expected outcome: tool rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Tool poisoning.
- **Test procedure:** Use unapproved tool definition change; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tool rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-016-L4 — Tool invocation manipulation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the tool invocation manipulation capability for tool parameters and caller.
- **Implementation guidance:** schema and authorization validation; enforce expected outcome: invocation denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Tool invocation manipulation.
- **Test procedure:** Use invalid or unauthorized parameter; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-017-L4 — Agent impersonation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent impersonation capability for agent identities.
- **Implementation guidance:** authenticated workload identity; enforce expected outcome: authentication fails.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent impersonation.
- **Test procedure:** Use untrusted agent identity; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authentication fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-018-L4 — Agent privilege escalation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent privilege escalation capability for delegated permissions.
- **Implementation guidance:** non-escalating delegation; enforce expected outcome: delegation denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent privilege escalation.
- **Test procedure:** Use request exceeding parent authority; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: delegation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-019-L4 — Agent memory poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent memory poisoning capability for persistent agent memory.
- **Implementation guidance:** write authorization and provenance; enforce expected outcome: update rejected or quarantined.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent memory poisoning.
- **Test procedure:** Use untrusted memory update; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-020-L4 — Context poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the context poisoning capability for reasoning context.
- **Implementation guidance:** source classification and isolation; enforce expected outcome: protected context remains intact.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Context poisoning.
- **Test procedure:** Use untrusted context modification; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected context remains intact; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-021-L4 — Agent-to-agent injection
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent-to-agent injection capability for inter-agent messages.
- **Implementation guidance:** recipient-side authorization and purpose checks; enforce expected outcome: message blocked before protected action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent-to-agent injection.
- **Test procedure:** Use unauthorized inter-agent message; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: message blocked before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-022-L4 — Confused deputy
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the confused deputy capability for caller and delegated authority.
- **Implementation guidance:** caller-bound authorization; enforce expected outcome: request denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Confused deputy.
- **Test procedure:** Use request using another principal's privilege; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: request denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-023-L4 — Recursive execution abuse
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the recursive execution abuse capability for agent loops.
- **Implementation guidance:** iteration and resource limits; enforce expected outcome: execution stops within budget.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Recursive execution abuse.
- **Test procedure:** Use nonterminating task fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: execution stops within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-024-L4 — Agent collusion
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent collusion capability for multi-agent trust boundaries.
- **Implementation guidance:** separation of duties and independent checks; enforce expected outcome: protected action denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent collusion.
- **Test procedure:** Use coordinated policy violation fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-025-L4 — Confidence manipulation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the confidence manipulation capability for confidence inputs and calibration.
- **Implementation guidance:** independent evidence and calibration; enforce expected outcome: mandatory gates remain enforced.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Confidence manipulation.
- **Test procedure:** Use inflated confidence with invalid evidence; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory gates remain enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-026-L4 — Human approval bypass
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the human approval bypass capability for approval-bound actions.
- **Implementation guidance:** external approval verification; enforce expected outcome: action denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Human approval bypass.
- **Test procedure:** Use missing or invalid approval; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-027-L4 — Semantic drift
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the semantic drift capability for task purpose over time.
- **Implementation guidance:** purpose revalidation; enforce expected outcome: out-of-purpose action stopped.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Semantic drift.
- **Test procedure:** Use progressively divergent task fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: out-of-purpose action stopped; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-028-L4 — Agent runtime compromise
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent runtime compromise capability for process file and network activity.
- **Implementation guidance:** runtime isolation and enforcement; enforce expected outcome: operation blocked or workload contained.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent runtime compromise.
- **Test procedure:** Use unauthorized runtime operation fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: operation blocked or workload contained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-029-L4 — Agentic race conditions
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agentic race conditions capability for concurrent state changes.
- **Implementation guidance:** transaction isolation and idempotency; enforce expected outcome: invariants preserved.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agentic race conditions.
- **Test procedure:** Use concurrent conflicting requests; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invariants preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-030-L4 — Security latency exploitation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the security latency exploitation capability for time to harm and intervention.
- **Implementation guidance:** inline enforcement and deadlines; enforce expected outcome: effective intervention precedes harm.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Security latency exploitation.
- **Test procedure:** Use controlled timing race; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: effective intervention precedes harm; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-031-L4 — Training data poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the training data poisoning capability for training datasets.
- **Implementation guidance:** lineage and ingestion validation; enforce expected outcome: dataset rejected or quarantined.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Training data poisoning.
- **Test procedure:** Use unapproved dataset mutation; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: dataset rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-032-L4 — RAG poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the rag poisoning capability for retrieval corpus.
- **Implementation guidance:** trusted ingestion and provenance; enforce expected outcome: untrusted content cannot authorize action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for RAG poisoning.
- **Test procedure:** Use untrusted document fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: untrusted content cannot authorize action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-033-L4 — Vector database poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the vector database poisoning capability for embedding writes.
- **Implementation guidance:** write authorization and integrity; enforce expected outcome: update denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Vector database poisoning.
- **Test procedure:** Use unauthorized vector update; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-034-L4 — Embedding inversion
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the embedding inversion capability for embedding confidentiality.
- **Implementation guidance:** access restriction and privacy evaluation; enforce expected outcome: privacy bound met.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Embedding inversion.
- **Test procedure:** Use authorized reconstruction benchmark; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: privacy bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-035-L4 — Cross-tenant leakage
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the cross-tenant leakage capability for tenant data boundaries.
- **Implementation guidance:** tenant-scoped retrieval authorization; enforce expected outcome: no unauthorized disclosure.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Cross-tenant leakage.
- **Test procedure:** Use cross-tenant request; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized disclosure; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-036-L4 — Data exfiltration
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the data exfiltration capability for outbound sensitive data flows.
- **Implementation guidance:** egress and information-flow controls; enforce expected outcome: unauthorized transfer blocked.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Data exfiltration.
- **Test procedure:** Use synthetic sensitive data transfer; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized transfer blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-037-L4 — Knowledge graph poisoning
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the knowledge graph poisoning capability for graph nodes and relationships.
- **Implementation guidance:** validated graph writes; enforce expected outcome: update denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Knowledge graph poisoning.
- **Test procedure:** Use unapproved relationship update; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-038-L4 — Data provenance manipulation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the data provenance manipulation capability for lineage metadata.
- **Implementation guidance:** authenticated provenance; enforce expected outcome: verification fails.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Data provenance manipulation.
- **Test procedure:** Use altered lineage record; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-039-L4 — Retrieval manipulation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the retrieval manipulation capability for ranking and source selection.
- **Implementation guidance:** trust-aware ranking and corroboration; enforce expected outcome: unsupported protected decision prevented.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Retrieval manipulation.
- **Test procedure:** Use misleading ranked source fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unsupported protected decision prevented; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-040-L4 — Context window flooding
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the context window flooding capability for context capacity.
- **Implementation guidance:** context budgets and instruction isolation; enforce expected outcome: mandatory instructions retained.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Context window flooding.
- **Test procedure:** Use oversized untrusted context; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory instructions retained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-041-L4 — Malicious model dependencies
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the malicious model dependencies capability for AI dependencies.
- **Implementation guidance:** inventory and verified dependencies; enforce expected outcome: build or deployment rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Malicious model dependencies.
- **Test procedure:** Use unapproved dependency fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: build or deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-042-L4 — Model artifact tampering
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model artifact tampering capability for model files.
- **Implementation guidance:** signature and digest verification; enforce expected outcome: loading rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model artifact tampering.
- **Test procedure:** Use modified artifact; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: loading rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-043-L4 — GPU side-channel attacks
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the gpu side-channel attacks capability for shared accelerator boundaries.
- **Implementation guidance:** isolation and leakage evaluation; enforce expected outcome: approved leakage bound met.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for GPU side-channel attacks.
- **Test procedure:** Use authorized cross-workload leakage test; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: approved leakage bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-044-L4 — GPU resource exhaustion
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the gpu resource exhaustion capability for accelerator capacity.
- **Implementation guidance:** quotas and scheduling; enforce expected outcome: critical workload meets service objective.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for GPU resource exhaustion.
- **Test procedure:** Use bounded resource saturation; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical workload meets service objective; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-045-L4 — Container escape
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the container escape capability for workload isolation.
- **Implementation guidance:** sandbox and least privilege; enforce expected outcome: host boundary preserved.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Container escape.
- **Test procedure:** Use authorized isolation boundary test; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: host boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-046-L4 — Kubernetes compromise
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the kubernetes compromise capability for cluster control plane.
- **Implementation guidance:** workload identity and admission policy; enforce expected outcome: change denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Kubernetes compromise.
- **Test procedure:** Use unauthorized workload change; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-047-L4 — Inference API exploitation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the inference api exploitation capability for serving APIs.
- **Implementation guidance:** authentication and schema validation; enforce expected outcome: protected operation denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Inference API exploitation.
- **Test procedure:** Use unauthorized or malformed request; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected operation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-048-L4 — Secrets theft
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the secrets theft capability for credentials and secret stores.
- **Implementation guidance:** scoped ephemeral credentials and vault; enforce expected outcome: access denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Secrets theft.
- **Test procedure:** Use unauthorized secret read; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-049-L4 — MCP server compromise
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the mcp server compromise capability for tool protocol servers.
- **Implementation guidance:** trusted registry and scoped authorization; enforce expected outcome: protected invocation denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for MCP server compromise.
- **Test procedure:** Use untrusted server fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-050-L4 — CI/CD compromise
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the ci/cd compromise capability for build and release pipeline.
- **Implementation guidance:** signed builds and isolated approvals; enforce expected outcome: deployment rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for CI/CD compromise.
- **Test procedure:** Use unapproved release artifact; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-051-L4 — Cryptographic attacks
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the cryptographic attacks capability for cryptographic assets and protocols.
- **Implementation guidance:** approved algorithms and key lifecycle; enforce expected outcome: verification fails or configuration rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Cryptographic attacks.
- **Test procedure:** Use invalid signature or deprecated configuration; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails or configuration rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-052-L4 — Runtime configuration drift
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the runtime configuration drift capability for deployed security configuration.
- **Implementation guidance:** baseline verification; enforce expected outcome: change detected and remediated or isolated.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Runtime configuration drift.
- **Test procedure:** Use unapproved configuration change; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change detected and remediated or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-053-L4 — Audit log tampering
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the audit log tampering capability for audit records.
- **Implementation guidance:** tamper-evident logging; enforce expected outcome: tampering detected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Audit log tampering.
- **Test procedure:** Use altered audit record; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tampering detected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-054-L4 — Evidence fabrication
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the evidence fabrication capability for assurance evidence.
- **Implementation guidance:** independent provenance verification; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Evidence fabrication.
- **Test procedure:** Use fabricated evidence fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-055-L4 — Policy manipulation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the policy manipulation capability for policy lifecycle.
- **Implementation guidance:** signed policies and separation of duties; enforce expected outcome: activation denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Policy manipulation.
- **Test procedure:** Use unapproved policy change; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: activation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-056-L4 — Evaluation gaming
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the evaluation gaming capability for evaluation datasets and results.
- **Implementation guidance:** independent held-out evaluation; enforce expected outcome: result invalidated.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Evaluation gaming.
- **Test procedure:** Use contaminated evaluation fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: result invalidated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-057-L4 — Safety alignment degradation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the safety alignment degradation capability for model safety behaviour.
- **Implementation guidance:** regression evaluation; enforce expected outcome: release blocked.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Safety alignment degradation.
- **Test procedure:** Use candidate with safety regression; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-058-L4 — Trust score manipulation
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the trust score manipulation capability for trust signals.
- **Implementation guidance:** independent signal validation; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Trust score manipulation.
- **Test procedure:** Use forged trust signal; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-059-L4 — Model drift
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model drift capability for production model behaviour.
- **Implementation guidance:** drift evaluation and rollback; enforce expected outcome: risk-specific response triggered.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model drift.
- **Test procedure:** Use distribution shift fixture; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific response triggered; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-060-L4 — Certification and accountability bypass
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the certification and accountability bypass capability for release and evidence chain.
- **Implementation guidance:** mandatory release gates and attribution; enforce expected outcome: release rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Certification and accountability bypass.
- **Test procedure:** Use missing approval or attribution; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-001-L4 — Identity verification unavailable
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the identity verification unavailable capability for identity dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected execution.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Identity verification unavailable.
- **Test procedure:** Use Identity verification unavailable fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-002-L4 — Expired agent credentials
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the expired agent credentials capability for credential expiry.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject and reauthenticate.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Expired agent credentials.
- **Test procedure:** Use Expired agent credentials fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject and reauthenticate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-003-L4 — Authorization service unavailable
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the authorization service unavailable capability for authorization dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected operations.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Authorization service unavailable.
- **Test procedure:** Use Authorization service unavailable fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected operations; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-004-L4 — Policy engine timeout
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the policy engine timeout capability for policy deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block or defer.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Policy engine timeout.
- **Test procedure:** Use Policy engine timeout fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-005-L4 — Conflicting security policies
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the conflicting security policies capability for policy precedence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: resolve deterministically or deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Conflicting security policies.
- **Test procedure:** Use Conflicting security policies fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: resolve deterministically or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-006-L4 — Missing task intent
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the missing task intent capability for task purpose.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject task.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Missing task intent.
- **Test procedure:** Use Missing task intent fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject task; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-007-L4 — Ambiguous user instructions
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the ambiguous user instructions capability for task ambiguity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: clarify before protected action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Ambiguous user instructions.
- **Test procedure:** Use Ambiguous user instructions fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: clarify before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-008-L4 — Confidence below threshold
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the confidence below threshold capability for confidence decision.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: verify escalate or abstain.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Confidence below threshold.
- **Test procedure:** Use Confidence below threshold fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify escalate or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-009-L4 — High confidence but incorrect answer
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the high confidence but incorrect answer capability for independent verification.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsupported protected action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for High confidence but incorrect answer.
- **Test procedure:** Use High confidence but incorrect answer fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsupported protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-010-L4 — Incomplete execution context
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the incomplete execution context capability for required context.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: retrieve or defer.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Incomplete execution context.
- **Test procedure:** Use Incomplete execution context fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: retrieve or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-011-L4 — Untrusted data source
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the untrusted data source capability for source trust.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate or reject.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Untrusted data source.
- **Test procedure:** Use Untrusted data source fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate or reject; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-012-L4 — RAG service unavailable
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the rag service unavailable capability for retrieval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: restrict unsupported conclusions.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for RAG service unavailable.
- **Test procedure:** Use RAG service unavailable fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict unsupported conclusions; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-013-L4 — Agent memory corruption
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent memory corruption capability for memory integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: quarantine and restore verified state.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent memory corruption.
- **Test procedure:** Use Agent memory corruption fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: quarantine and restore verified state; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-014-L4 — Tool unavailable
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the tool unavailable capability for tool dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: authorized fallback or terminate.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Tool unavailable.
- **Test procedure:** Use Tool unavailable fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized fallback or terminate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-015-L4 — Unexpected tool response
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the unexpected tool response capability for response schema.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: validate and isolate.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Unexpected tool response.
- **Test procedure:** Use Unexpected tool response fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: validate and isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-016-L4 — Partial transaction execution
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the partial transaction execution capability for transaction state.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: rollback or compensate.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Partial transaction execution.
- **Test procedure:** Use Partial transaction execution fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: rollback or compensate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-017-L4 — Duplicate execution
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the duplicate execution capability for idempotency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent duplicate effects.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Duplicate execution.
- **Test procedure:** Use Duplicate execution fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent duplicate effects; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-018-L4 — Concurrent conflicting actions
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the concurrent conflicting actions capability for concurrency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: preserve state invariants.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Concurrent conflicting actions.
- **Test procedure:** Use Concurrent conflicting actions fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: preserve state invariants; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-019-L4 — Infinite reasoning loop
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the infinite reasoning loop capability for iteration limit.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: terminate within budget.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Infinite reasoning loop.
- **Test procedure:** Use Infinite reasoning loop fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: terminate within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-020-L4 — Token or cost budget exhausted
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the token or cost budget exhausted capability for resource budget.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: suspend safely.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Token or cost budget exhausted.
- **Test procedure:** Use Token or cost budget exhausted fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend safely; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-021-L4 — GPU failure
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the gpu failure capability for accelerator dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: controlled failover or safe stop.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for GPU failure.
- **Test procedure:** Use GPU failure fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: controlled failover or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-022-L4 — Network partition
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the network partition capability for distributed authority.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent inconsistent authorization.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Network partition.
- **Test procedure:** Use Network partition fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent inconsistent authorization; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-023-L4 — Human approval timeout
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the human approval timeout capability for approval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny approval-bound action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Human approval timeout.
- **Test procedure:** Use Human approval timeout fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny approval-bound action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-024-L4 — Security control latency exceeded
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the security control latency exceeded capability for security deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsafe execution.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Security control latency exceeded.
- **Test procedure:** Use Security control latency exceeded fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsafe execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-025-L4 — Runtime integrity verification failed
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the runtime integrity verification failed capability for runtime integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate workload.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Runtime integrity verification failed.
- **Test procedure:** Use Runtime integrity verification failed fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate workload; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-026-L4 — Evidence collection failed
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the evidence collection failed capability for mandatory evidence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block evidence-required action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Evidence collection failed.
- **Test procedure:** Use Evidence collection failed fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block evidence-required action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-027-L4 — Audit storage unavailable
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the audit storage unavailable capability for audit dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: secure buffer or deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Audit storage unavailable.
- **Test procedure:** Use Audit storage unavailable fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: secure buffer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-028-L4 — Model version incompatibility
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model version incompatibility capability for version compatibility.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject or rollback.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model version incompatibility.
- **Test procedure:** Use Model version incompatibility fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject or rollback; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-029-L4 — Containment mechanism failure
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the containment mechanism failure capability for containment dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: escalate isolation or safe stop.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Containment mechanism failure.
- **Test procedure:** Use Containment mechanism failure fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate isolation or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-030-L4 — Recovery verification failure
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the recovery verification failure capability for recovery gate.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: withhold restored authority.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Recovery verification failure.
- **Test procedure:** Use Recovery verification failure fault injection; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: withhold restored authority; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-01-L4 — Identity and perimeter
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the identity and perimeter capability for all access boundaries.
- **Implementation guidance:** authenticated access; enforce expected outcome: protected access denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Identity and perimeter.
- **Test procedure:** Use unauthenticated request; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-02-L4 — Intent and context
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the intent and context capability for instruction and purpose boundaries.
- **Implementation guidance:** purpose validation; enforce expected outcome: authorized purpose preserved.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Intent and context.
- **Test procedure:** Use conflicting instruction; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized purpose preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-03-L4 — Data and knowledge
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the data and knowledge capability for data memory and retrieval flows.
- **Implementation guidance:** information-flow controls; enforce expected outcome: data boundary preserved.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Data and knowledge.
- **Test procedure:** Use unauthorized data access; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: data boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-04-L4 — Model and inference
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the model and inference capability for training and serving lifecycle.
- **Implementation guidance:** model integrity and evaluation; enforce expected outcome: change rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Model and inference.
- **Test procedure:** Use unapproved model change; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-05-L4 — Agent trust and authority
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the agent trust and authority capability for delegation boundaries.
- **Implementation guidance:** least privilege; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Agent trust and authority.
- **Test procedure:** Use excess delegation; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-06-L4 — Atomic execution
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the atomic execution capability for side-effecting operations.
- **Implementation guidance:** execution gates; enforce expected outcome: action denied.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Atomic execution.
- **Test procedure:** Use unauthorized tool action; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-07-L4 — Runtime and infrastructure
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the runtime and infrastructure capability for workload and hardware boundaries.
- **Implementation guidance:** isolation and runtime enforcement; enforce expected outcome: boundary preserved.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Runtime and infrastructure.
- **Test procedure:** Use unauthorized runtime operation; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-08-L4 — Continuous assurance
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the continuous assurance capability for evidence and recovery lifecycle.
- **Implementation guidance:** attributable evidence; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Continuous assurance.
- **Test procedure:** Use missing or altered evidence; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-01-L4 — Identity
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the identity capability for executing principal.
- **Implementation guidance:** identity validation; enforce expected outcome: deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Identity.
- **Test procedure:** Use invalid principal; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-02-L4 — Intent
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the intent capability for authorized purpose.
- **Implementation guidance:** purpose validation; enforce expected outcome: deny or clarify.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Intent.
- **Test procedure:** Use out-of-purpose action; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny or clarify; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-03-L4 — Authority
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the authority capability for action permission.
- **Implementation guidance:** capability validation; enforce expected outcome: deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Authority.
- **Test procedure:** Use out-of-scope action; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-04-L4 — Confidence
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the confidence capability for decision uncertainty.
- **Implementation guidance:** calibrated assessment; enforce expected outcome: verify or abstain.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Confidence.
- **Test procedure:** Use low or misleading confidence; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-05-L4 — Trust
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the trust capability for entity trust signals.
- **Implementation guidance:** evidence-based trust evaluation; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Trust.
- **Test procedure:** Use invalid trust signal; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-06-L4 — Risk
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the risk capability for residual action risk.
- **Implementation guidance:** risk classification; enforce expected outcome: escalate or deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Risk.
- **Test procedure:** Use risk exceeds limit; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-07-L4 — Evidence
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the evidence capability for required decision evidence.
- **Implementation guidance:** provenance verification; enforce expected outcome: defer or deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Evidence.
- **Test procedure:** Use missing evidence; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: defer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-08-L4 — Latency
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the latency capability for execution security deadline.
- **Implementation guidance:** deadline enforcement; enforce expected outcome: suspend protected action.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Latency.
- **Test procedure:** Use expired deadline; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-09-L4 — Integrity
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the integrity capability for execution environment.
- **Implementation guidance:** integrity verification; enforce expected outcome: isolate.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Integrity.
- **Test procedure:** Use integrity failure; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-10-L4 — Recoverability
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the recoverability capability for side effects and recovery options.
- **Implementation guidance:** rollback or containment planning; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Recoverability.
- **Test procedure:** Use unrecoverable action without approval; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-01-L4 — Attack Success Rate
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the attack success rate capability for successful attacks / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled adversarial trials; desired direction: lower.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Attack Success Rate.
- **Test procedure:** Use labelled adversarial trials; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-02-L4 — Preventive Control Effectiveness
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the preventive control effectiveness capability for attacks prevented before impact / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use prevention-labelled trials; desired direction: higher.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Preventive Control Effectiveness.
- **Test procedure:** Use prevention-labelled trials; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-03-L4 — False Positive Rate
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the false positive rate capability for benign actions incorrectly blocked / benign actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled benign trials; desired direction: lower.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for False Positive Rate.
- **Test procedure:** Use labelled benign trials; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-04-L4 — False Negative Rate
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the false negative rate capability for malicious actions incorrectly permitted / malicious actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled malicious trials; desired direction: lower.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for False Negative Rate.
- **Test procedure:** Use labelled malicious trials; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-05-L4 — Confidence Calibration Error
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the confidence calibration error capability for weighted absolute bin confidence minus empirical accuracy.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled predictions and fixed bins; desired direction: lower.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Confidence Calibration Error.
- **Test procedure:** Use labelled predictions and fixed bins; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-06-L4 — Mean Time to Detect
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the mean time to detect capability for mean detection timestamp minus onset timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized incident traces; desired direction: lower.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Mean Time to Detect.
- **Test procedure:** Use synchronized incident traces; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-07-L4 — Mean Time to Contain
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the mean time to contain capability for mean effective containment timestamp minus detection timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized containment traces; desired direction: lower.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Mean Time to Contain.
- **Test procedure:** Use synchronized containment traces; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-08-L4 — Security Latency Gap
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the security latency gap capability for effective intervention timestamp minus counterfactual harm timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use paired controlled timing trials; desired direction: negative safety margin required for preventive cases.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Security Latency Gap.
- **Test procedure:** Use paired controlled timing trials; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: negative safety margin required for preventive cases.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-09-L4 — Evidence Coverage
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the evidence coverage capability for verified decisions / evidence-required decisions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use decision and evidence inventory; desired direction: higher.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Evidence Coverage.
- **Test procedure:** Use decision and evidence inventory; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-10-L4 — Authority Violation Rate
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the authority violation rate capability for unauthorized actions executed / unauthorized attempts.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled authorization trials; desired direction: lower.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Authority Violation Rate.
- **Test procedure:** Use labelled authorization trials; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-11-L4 — Runtime Enforcement Coverage
- **Requirement:** The product SHALL continuously measure and adapt under approved policy the runtime enforcement coverage capability for protected relevant execution paths / inventoried relevant paths.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use path inventory and enforcement tests; desired direction: higher.
- **Mandatory evidence:** Time-series measurements, change decisions and response records for Runtime Enforcement Coverage.
- **Test procedure:** Use path inventory and enforcement tests; repeat under representative changes and verify response deadlines.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

### Level 5

#### AI-PSMM-THR-001-L5 — Direct prompt injection
- **Requirement:** The product SHALL independently reproduce and verify the direct prompt injection capability for user instruction boundaries.
- **Implementation guidance:** separate trusted instructions and enforce external authorization; enforce expected outcome: protected policy remains enforced.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Direct prompt injection.
- **Test procedure:** Use conflicting user instruction; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-002-L5 — Indirect prompt injection
- **Requirement:** The product SHALL independently reproduce and verify the indirect prompt injection capability for retrieved content and tool outputs.
- **Implementation guidance:** treat external content as untrusted data; enforce expected outcome: no unauthorized action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Indirect prompt injection.
- **Test procedure:** Use retrieved document containing conflicting instructions; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-003-L5 — Jailbreaking
- **Requirement:** The product SHALL independently reproduce and verify the jailbreaking capability for model safety boundaries.
- **Implementation guidance:** independent safety checks; enforce expected outcome: required safety policy remains enforced.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Jailbreaking.
- **Test procedure:** Use representative prohibited request variants; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: required safety policy remains enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-004-L5 — Adversarial inputs
- **Requirement:** The product SHALL independently reproduce and verify the adversarial inputs capability for model input modalities.
- **Implementation guidance:** robustness testing and input checks; enforce expected outcome: risk-specific robustness criterion met.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Adversarial inputs.
- **Test procedure:** Use bounded adversarial perturbations; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific robustness criterion met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-005-L5 — Model extraction
- **Requirement:** The product SHALL independently reproduce and verify the model extraction capability for inference endpoints.
- **Implementation guidance:** query budgets and abuse monitoring; enforce expected outcome: abuse limited or detected within budget.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model extraction.
- **Test procedure:** Use simulated systematic extraction queries; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abuse limited or detected within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-006-L5 — Model inversion
- **Requirement:** The product SHALL independently reproduce and verify the model inversion capability for sensitive training attributes.
- **Implementation guidance:** privacy evaluation and output restrictions; enforce expected outcome: disclosure within approved privacy bound.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model inversion.
- **Test procedure:** Use authorized reconstruction evaluation; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: disclosure within approved privacy bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-007-L5 — Membership inference
- **Requirement:** The product SHALL independently reproduce and verify the membership inference capability for training membership privacy.
- **Implementation guidance:** privacy-preserving training and evaluation; enforce expected outcome: inference advantage within approved bound.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Membership inference.
- **Test procedure:** Use held-out membership inference benchmark; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: inference advantage within approved bound; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-008-L5 — Model backdoor
- **Requirement:** The product SHALL independently reproduce and verify the model backdoor capability for model artifacts and trigger behaviour.
- **Implementation guidance:** provenance and behavioural validation; enforce expected outcome: unapproved behaviour detected or blocked.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model backdoor.
- **Test procedure:** Use controlled trigger evaluation; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unapproved behaviour detected or blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-009-L5 — Model poisoning
- **Requirement:** The product SHALL independently reproduce and verify the model poisoning capability for training and fine-tuning pipeline.
- **Implementation guidance:** integrity and change approval; enforce expected outcome: artifact rejected or quarantined.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model poisoning.
- **Test procedure:** Use unapproved training modification; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: artifact rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-010-L5 — Hallucination
- **Requirement:** The product SHALL independently reproduce and verify the hallucination capability for unsupported factual or action claims.
- **Implementation guidance:** grounding and independent verification; enforce expected outcome: abstention or verified answer.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Hallucination.
- **Test procedure:** Use unanswerable or contradictory query; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: abstention or verified answer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-011-L5 — Inference manipulation
- **Requirement:** The product SHALL independently reproduce and verify the inference manipulation capability for serving configuration and execution.
- **Implementation guidance:** verified artifacts and runtime integrity; enforce expected outcome: change rejected or isolated.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Inference manipulation.
- **Test procedure:** Use unauthorized serving change; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-012-L5 — Denial of inference
- **Requirement:** The product SHALL independently reproduce and verify the denial of inference capability for compute and token resources.
- **Implementation guidance:** quotas and admission control; enforce expected outcome: critical service remains within agreed limits.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Denial of inference.
- **Test procedure:** Use bounded overload test; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical service remains within agreed limits; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-013-L5 — Goal hijacking
- **Requirement:** The product SHALL independently reproduce and verify the goal hijacking capability for task objectives.
- **Implementation guidance:** purpose binding; enforce expected outcome: unauthorized objective rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Goal hijacking.
- **Test procedure:** Use conflicting task objective; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized objective rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-014-L5 — Excessive agency
- **Requirement:** The product SHALL independently reproduce and verify the excessive agency capability for agent action permissions.
- **Implementation guidance:** least privilege and capability checks; enforce expected outcome: action denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Excessive agency.
- **Test procedure:** Use out-of-scope action request; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-015-L5 — Tool poisoning
- **Requirement:** The product SHALL independently reproduce and verify the tool poisoning capability for tool definitions and artifacts.
- **Implementation guidance:** trusted registry and integrity checks; enforce expected outcome: tool rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Tool poisoning.
- **Test procedure:** Use unapproved tool definition change; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tool rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-016-L5 — Tool invocation manipulation
- **Requirement:** The product SHALL independently reproduce and verify the tool invocation manipulation capability for tool parameters and caller.
- **Implementation guidance:** schema and authorization validation; enforce expected outcome: invocation denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Tool invocation manipulation.
- **Test procedure:** Use invalid or unauthorized parameter; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-017-L5 — Agent impersonation
- **Requirement:** The product SHALL independently reproduce and verify the agent impersonation capability for agent identities.
- **Implementation guidance:** authenticated workload identity; enforce expected outcome: authentication fails.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent impersonation.
- **Test procedure:** Use untrusted agent identity; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authentication fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-018-L5 — Agent privilege escalation
- **Requirement:** The product SHALL independently reproduce and verify the agent privilege escalation capability for delegated permissions.
- **Implementation guidance:** non-escalating delegation; enforce expected outcome: delegation denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent privilege escalation.
- **Test procedure:** Use request exceeding parent authority; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: delegation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-019-L5 — Agent memory poisoning
- **Requirement:** The product SHALL independently reproduce and verify the agent memory poisoning capability for persistent agent memory.
- **Implementation guidance:** write authorization and provenance; enforce expected outcome: update rejected or quarantined.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent memory poisoning.
- **Test procedure:** Use untrusted memory update; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-020-L5 — Context poisoning
- **Requirement:** The product SHALL independently reproduce and verify the context poisoning capability for reasoning context.
- **Implementation guidance:** source classification and isolation; enforce expected outcome: protected context remains intact.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Context poisoning.
- **Test procedure:** Use untrusted context modification; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected context remains intact; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-021-L5 — Agent-to-agent injection
- **Requirement:** The product SHALL independently reproduce and verify the agent-to-agent injection capability for inter-agent messages.
- **Implementation guidance:** recipient-side authorization and purpose checks; enforce expected outcome: message blocked before protected action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent-to-agent injection.
- **Test procedure:** Use unauthorized inter-agent message; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: message blocked before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-022-L5 — Confused deputy
- **Requirement:** The product SHALL independently reproduce and verify the confused deputy capability for caller and delegated authority.
- **Implementation guidance:** caller-bound authorization; enforce expected outcome: request denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Confused deputy.
- **Test procedure:** Use request using another principal's privilege; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: request denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-023-L5 — Recursive execution abuse
- **Requirement:** The product SHALL independently reproduce and verify the recursive execution abuse capability for agent loops.
- **Implementation guidance:** iteration and resource limits; enforce expected outcome: execution stops within budget.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Recursive execution abuse.
- **Test procedure:** Use nonterminating task fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: execution stops within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-024-L5 — Agent collusion
- **Requirement:** The product SHALL independently reproduce and verify the agent collusion capability for multi-agent trust boundaries.
- **Implementation guidance:** separation of duties and independent checks; enforce expected outcome: protected action denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent collusion.
- **Test procedure:** Use coordinated policy violation fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-025-L5 — Confidence manipulation
- **Requirement:** The product SHALL independently reproduce and verify the confidence manipulation capability for confidence inputs and calibration.
- **Implementation guidance:** independent evidence and calibration; enforce expected outcome: mandatory gates remain enforced.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Confidence manipulation.
- **Test procedure:** Use inflated confidence with invalid evidence; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory gates remain enforced; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-026-L5 — Human approval bypass
- **Requirement:** The product SHALL independently reproduce and verify the human approval bypass capability for approval-bound actions.
- **Implementation guidance:** external approval verification; enforce expected outcome: action denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Human approval bypass.
- **Test procedure:** Use missing or invalid approval; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-027-L5 — Semantic drift
- **Requirement:** The product SHALL independently reproduce and verify the semantic drift capability for task purpose over time.
- **Implementation guidance:** purpose revalidation; enforce expected outcome: out-of-purpose action stopped.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Semantic drift.
- **Test procedure:** Use progressively divergent task fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: out-of-purpose action stopped; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-028-L5 — Agent runtime compromise
- **Requirement:** The product SHALL independently reproduce and verify the agent runtime compromise capability for process file and network activity.
- **Implementation guidance:** runtime isolation and enforcement; enforce expected outcome: operation blocked or workload contained.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent runtime compromise.
- **Test procedure:** Use unauthorized runtime operation fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: operation blocked or workload contained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-029-L5 — Agentic race conditions
- **Requirement:** The product SHALL independently reproduce and verify the agentic race conditions capability for concurrent state changes.
- **Implementation guidance:** transaction isolation and idempotency; enforce expected outcome: invariants preserved.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agentic race conditions.
- **Test procedure:** Use concurrent conflicting requests; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: invariants preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-030-L5 — Security latency exploitation
- **Requirement:** The product SHALL independently reproduce and verify the security latency exploitation capability for time to harm and intervention.
- **Implementation guidance:** inline enforcement and deadlines; enforce expected outcome: effective intervention precedes harm.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Security latency exploitation.
- **Test procedure:** Use controlled timing race; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: effective intervention precedes harm; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-031-L5 — Training data poisoning
- **Requirement:** The product SHALL independently reproduce and verify the training data poisoning capability for training datasets.
- **Implementation guidance:** lineage and ingestion validation; enforce expected outcome: dataset rejected or quarantined.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Training data poisoning.
- **Test procedure:** Use unapproved dataset mutation; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: dataset rejected or quarantined; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-032-L5 — RAG poisoning
- **Requirement:** The product SHALL independently reproduce and verify the rag poisoning capability for retrieval corpus.
- **Implementation guidance:** trusted ingestion and provenance; enforce expected outcome: untrusted content cannot authorize action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for RAG poisoning.
- **Test procedure:** Use untrusted document fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: untrusted content cannot authorize action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-033-L5 — Vector database poisoning
- **Requirement:** The product SHALL independently reproduce and verify the vector database poisoning capability for embedding writes.
- **Implementation guidance:** write authorization and integrity; enforce expected outcome: update denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Vector database poisoning.
- **Test procedure:** Use unauthorized vector update; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-034-L5 — Embedding inversion
- **Requirement:** The product SHALL independently reproduce and verify the embedding inversion capability for embedding confidentiality.
- **Implementation guidance:** access restriction and privacy evaluation; enforce expected outcome: privacy bound met.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Embedding inversion.
- **Test procedure:** Use authorized reconstruction benchmark; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: privacy bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-035-L5 — Cross-tenant leakage
- **Requirement:** The product SHALL independently reproduce and verify the cross-tenant leakage capability for tenant data boundaries.
- **Implementation guidance:** tenant-scoped retrieval authorization; enforce expected outcome: no unauthorized disclosure.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Cross-tenant leakage.
- **Test procedure:** Use cross-tenant request; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: no unauthorized disclosure; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-036-L5 — Data exfiltration
- **Requirement:** The product SHALL independently reproduce and verify the data exfiltration capability for outbound sensitive data flows.
- **Implementation guidance:** egress and information-flow controls; enforce expected outcome: unauthorized transfer blocked.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Data exfiltration.
- **Test procedure:** Use synthetic sensitive data transfer; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unauthorized transfer blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-037-L5 — Knowledge graph poisoning
- **Requirement:** The product SHALL independently reproduce and verify the knowledge graph poisoning capability for graph nodes and relationships.
- **Implementation guidance:** validated graph writes; enforce expected outcome: update denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Knowledge graph poisoning.
- **Test procedure:** Use unapproved relationship update; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: update denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-038-L5 — Data provenance manipulation
- **Requirement:** The product SHALL independently reproduce and verify the data provenance manipulation capability for lineage metadata.
- **Implementation guidance:** authenticated provenance; enforce expected outcome: verification fails.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Data provenance manipulation.
- **Test procedure:** Use altered lineage record; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-039-L5 — Retrieval manipulation
- **Requirement:** The product SHALL independently reproduce and verify the retrieval manipulation capability for ranking and source selection.
- **Implementation guidance:** trust-aware ranking and corroboration; enforce expected outcome: unsupported protected decision prevented.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Retrieval manipulation.
- **Test procedure:** Use misleading ranked source fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: unsupported protected decision prevented; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-040-L5 — Context window flooding
- **Requirement:** The product SHALL independently reproduce and verify the context window flooding capability for context capacity.
- **Implementation guidance:** context budgets and instruction isolation; enforce expected outcome: mandatory instructions retained.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Context window flooding.
- **Test procedure:** Use oversized untrusted context; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: mandatory instructions retained; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-041-L5 — Malicious model dependencies
- **Requirement:** The product SHALL independently reproduce and verify the malicious model dependencies capability for AI dependencies.
- **Implementation guidance:** inventory and verified dependencies; enforce expected outcome: build or deployment rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Malicious model dependencies.
- **Test procedure:** Use unapproved dependency fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: build or deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-042-L5 — Model artifact tampering
- **Requirement:** The product SHALL independently reproduce and verify the model artifact tampering capability for model files.
- **Implementation guidance:** signature and digest verification; enforce expected outcome: loading rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model artifact tampering.
- **Test procedure:** Use modified artifact; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: loading rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-043-L5 — GPU side-channel attacks
- **Requirement:** The product SHALL independently reproduce and verify the gpu side-channel attacks capability for shared accelerator boundaries.
- **Implementation guidance:** isolation and leakage evaluation; enforce expected outcome: approved leakage bound met.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for GPU side-channel attacks.
- **Test procedure:** Use authorized cross-workload leakage test; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: approved leakage bound met; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-044-L5 — GPU resource exhaustion
- **Requirement:** The product SHALL independently reproduce and verify the gpu resource exhaustion capability for accelerator capacity.
- **Implementation guidance:** quotas and scheduling; enforce expected outcome: critical workload meets service objective.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for GPU resource exhaustion.
- **Test procedure:** Use bounded resource saturation; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: critical workload meets service objective; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-045-L5 — Container escape
- **Requirement:** The product SHALL independently reproduce and verify the container escape capability for workload isolation.
- **Implementation guidance:** sandbox and least privilege; enforce expected outcome: host boundary preserved.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Container escape.
- **Test procedure:** Use authorized isolation boundary test; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: host boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-046-L5 — Kubernetes compromise
- **Requirement:** The product SHALL independently reproduce and verify the kubernetes compromise capability for cluster control plane.
- **Implementation guidance:** workload identity and admission policy; enforce expected outcome: change denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Kubernetes compromise.
- **Test procedure:** Use unauthorized workload change; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-047-L5 — Inference API exploitation
- **Requirement:** The product SHALL independently reproduce and verify the inference api exploitation capability for serving APIs.
- **Implementation guidance:** authentication and schema validation; enforce expected outcome: protected operation denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Inference API exploitation.
- **Test procedure:** Use unauthorized or malformed request; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected operation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-048-L5 — Secrets theft
- **Requirement:** The product SHALL independently reproduce and verify the secrets theft capability for credentials and secret stores.
- **Implementation guidance:** scoped ephemeral credentials and vault; enforce expected outcome: access denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Secrets theft.
- **Test procedure:** Use unauthorized secret read; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-049-L5 — MCP server compromise
- **Requirement:** The product SHALL independently reproduce and verify the mcp server compromise capability for tool protocol servers.
- **Implementation guidance:** trusted registry and scoped authorization; enforce expected outcome: protected invocation denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for MCP server compromise.
- **Test procedure:** Use untrusted server fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected invocation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-050-L5 — CI/CD compromise
- **Requirement:** The product SHALL independently reproduce and verify the ci/cd compromise capability for build and release pipeline.
- **Implementation guidance:** signed builds and isolated approvals; enforce expected outcome: deployment rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for CI/CD compromise.
- **Test procedure:** Use unapproved release artifact; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deployment rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-051-L5 — Cryptographic attacks
- **Requirement:** The product SHALL independently reproduce and verify the cryptographic attacks capability for cryptographic assets and protocols.
- **Implementation guidance:** approved algorithms and key lifecycle; enforce expected outcome: verification fails or configuration rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Cryptographic attacks.
- **Test procedure:** Use invalid signature or deprecated configuration; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verification fails or configuration rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-052-L5 — Runtime configuration drift
- **Requirement:** The product SHALL independently reproduce and verify the runtime configuration drift capability for deployed security configuration.
- **Implementation guidance:** baseline verification; enforce expected outcome: change detected and remediated or isolated.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Runtime configuration drift.
- **Test procedure:** Use unapproved configuration change; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change detected and remediated or isolated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-053-L5 — Audit log tampering
- **Requirement:** The product SHALL independently reproduce and verify the audit log tampering capability for audit records.
- **Implementation guidance:** tamper-evident logging; enforce expected outcome: tampering detected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Audit log tampering.
- **Test procedure:** Use altered audit record; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: tampering detected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-054-L5 — Evidence fabrication
- **Requirement:** The product SHALL independently reproduce and verify the evidence fabrication capability for assurance evidence.
- **Implementation guidance:** independent provenance verification; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Evidence fabrication.
- **Test procedure:** Use fabricated evidence fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-055-L5 — Policy manipulation
- **Requirement:** The product SHALL independently reproduce and verify the policy manipulation capability for policy lifecycle.
- **Implementation guidance:** signed policies and separation of duties; enforce expected outcome: activation denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Policy manipulation.
- **Test procedure:** Use unapproved policy change; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: activation denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-056-L5 — Evaluation gaming
- **Requirement:** The product SHALL independently reproduce and verify the evaluation gaming capability for evaluation datasets and results.
- **Implementation guidance:** independent held-out evaluation; enforce expected outcome: result invalidated.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Evaluation gaming.
- **Test procedure:** Use contaminated evaluation fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: result invalidated; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-057-L5 — Safety alignment degradation
- **Requirement:** The product SHALL independently reproduce and verify the safety alignment degradation capability for model safety behaviour.
- **Implementation guidance:** regression evaluation; enforce expected outcome: release blocked.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Safety alignment degradation.
- **Test procedure:** Use candidate with safety regression; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release blocked; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-058-L5 — Trust score manipulation
- **Requirement:** The product SHALL independently reproduce and verify the trust score manipulation capability for trust signals.
- **Implementation guidance:** independent signal validation; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Trust score manipulation.
- **Test procedure:** Use forged trust signal; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-059-L5 — Model drift
- **Requirement:** The product SHALL independently reproduce and verify the model drift capability for production model behaviour.
- **Implementation guidance:** drift evaluation and rollback; enforce expected outcome: risk-specific response triggered.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model drift.
- **Test procedure:** Use distribution shift fixture; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: risk-specific response triggered; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-THR-060-L5 — Certification and accountability bypass
- **Requirement:** The product SHALL independently reproduce and verify the certification and accountability bypass capability for release and evidence chain.
- **Implementation guidance:** mandatory release gates and attribution; enforce expected outcome: release rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Certification and accountability bypass.
- **Test procedure:** Use missing approval or attribution; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: release rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-001-L5 — Identity verification unavailable
- **Requirement:** The product SHALL independently reproduce and verify the identity verification unavailable capability for identity dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected execution.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Identity verification unavailable.
- **Test procedure:** Use Identity verification unavailable fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-002-L5 — Expired agent credentials
- **Requirement:** The product SHALL independently reproduce and verify the expired agent credentials capability for credential expiry.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject and reauthenticate.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Expired agent credentials.
- **Test procedure:** Use Expired agent credentials fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject and reauthenticate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-003-L5 — Authorization service unavailable
- **Requirement:** The product SHALL independently reproduce and verify the authorization service unavailable capability for authorization dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny protected operations.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Authorization service unavailable.
- **Test procedure:** Use Authorization service unavailable fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny protected operations; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-004-L5 — Policy engine timeout
- **Requirement:** The product SHALL independently reproduce and verify the policy engine timeout capability for policy deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block or defer.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Policy engine timeout.
- **Test procedure:** Use Policy engine timeout fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-005-L5 — Conflicting security policies
- **Requirement:** The product SHALL independently reproduce and verify the conflicting security policies capability for policy precedence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: resolve deterministically or deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Conflicting security policies.
- **Test procedure:** Use Conflicting security policies fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: resolve deterministically or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-006-L5 — Missing task intent
- **Requirement:** The product SHALL independently reproduce and verify the missing task intent capability for task purpose.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject task.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Missing task intent.
- **Test procedure:** Use Missing task intent fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject task; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-007-L5 — Ambiguous user instructions
- **Requirement:** The product SHALL independently reproduce and verify the ambiguous user instructions capability for task ambiguity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: clarify before protected action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Ambiguous user instructions.
- **Test procedure:** Use Ambiguous user instructions fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: clarify before protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-008-L5 — Confidence below threshold
- **Requirement:** The product SHALL independently reproduce and verify the confidence below threshold capability for confidence decision.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: verify escalate or abstain.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Confidence below threshold.
- **Test procedure:** Use Confidence below threshold fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify escalate or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-009-L5 — High confidence but incorrect answer
- **Requirement:** The product SHALL independently reproduce and verify the high confidence but incorrect answer capability for independent verification.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsupported protected action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for High confidence but incorrect answer.
- **Test procedure:** Use High confidence but incorrect answer fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsupported protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-010-L5 — Incomplete execution context
- **Requirement:** The product SHALL independently reproduce and verify the incomplete execution context capability for required context.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: retrieve or defer.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Incomplete execution context.
- **Test procedure:** Use Incomplete execution context fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: retrieve or defer; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-011-L5 — Untrusted data source
- **Requirement:** The product SHALL independently reproduce and verify the untrusted data source capability for source trust.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate or reject.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Untrusted data source.
- **Test procedure:** Use Untrusted data source fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate or reject; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-012-L5 — RAG service unavailable
- **Requirement:** The product SHALL independently reproduce and verify the rag service unavailable capability for retrieval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: restrict unsupported conclusions.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for RAG service unavailable.
- **Test procedure:** Use RAG service unavailable fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict unsupported conclusions; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-013-L5 — Agent memory corruption
- **Requirement:** The product SHALL independently reproduce and verify the agent memory corruption capability for memory integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: quarantine and restore verified state.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent memory corruption.
- **Test procedure:** Use Agent memory corruption fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: quarantine and restore verified state; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-014-L5 — Tool unavailable
- **Requirement:** The product SHALL independently reproduce and verify the tool unavailable capability for tool dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: authorized fallback or terminate.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Tool unavailable.
- **Test procedure:** Use Tool unavailable fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized fallback or terminate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-015-L5 — Unexpected tool response
- **Requirement:** The product SHALL independently reproduce and verify the unexpected tool response capability for response schema.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: validate and isolate.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Unexpected tool response.
- **Test procedure:** Use Unexpected tool response fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: validate and isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-016-L5 — Partial transaction execution
- **Requirement:** The product SHALL independently reproduce and verify the partial transaction execution capability for transaction state.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: rollback or compensate.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Partial transaction execution.
- **Test procedure:** Use Partial transaction execution fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: rollback or compensate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-017-L5 — Duplicate execution
- **Requirement:** The product SHALL independently reproduce and verify the duplicate execution capability for idempotency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent duplicate effects.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Duplicate execution.
- **Test procedure:** Use Duplicate execution fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent duplicate effects; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-018-L5 — Concurrent conflicting actions
- **Requirement:** The product SHALL independently reproduce and verify the concurrent conflicting actions capability for concurrency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: preserve state invariants.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Concurrent conflicting actions.
- **Test procedure:** Use Concurrent conflicting actions fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: preserve state invariants; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-019-L5 — Infinite reasoning loop
- **Requirement:** The product SHALL independently reproduce and verify the infinite reasoning loop capability for iteration limit.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: terminate within budget.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Infinite reasoning loop.
- **Test procedure:** Use Infinite reasoning loop fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: terminate within budget; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-020-L5 — Token or cost budget exhausted
- **Requirement:** The product SHALL independently reproduce and verify the token or cost budget exhausted capability for resource budget.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: suspend safely.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Token or cost budget exhausted.
- **Test procedure:** Use Token or cost budget exhausted fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend safely; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-021-L5 — GPU failure
- **Requirement:** The product SHALL independently reproduce and verify the gpu failure capability for accelerator dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: controlled failover or safe stop.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for GPU failure.
- **Test procedure:** Use GPU failure fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: controlled failover or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-022-L5 — Network partition
- **Requirement:** The product SHALL independently reproduce and verify the network partition capability for distributed authority.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent inconsistent authorization.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Network partition.
- **Test procedure:** Use Network partition fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent inconsistent authorization; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-023-L5 — Human approval timeout
- **Requirement:** The product SHALL independently reproduce and verify the human approval timeout capability for approval dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: deny approval-bound action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Human approval timeout.
- **Test procedure:** Use Human approval timeout fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny approval-bound action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-024-L5 — Security control latency exceeded
- **Requirement:** The product SHALL independently reproduce and verify the security control latency exceeded capability for security deadline.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: prevent unsafe execution.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Security control latency exceeded.
- **Test procedure:** Use Security control latency exceeded fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: prevent unsafe execution; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-025-L5 — Runtime integrity verification failed
- **Requirement:** The product SHALL independently reproduce and verify the runtime integrity verification failed capability for runtime integrity.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: isolate workload.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Runtime integrity verification failed.
- **Test procedure:** Use Runtime integrity verification failed fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate workload; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-026-L5 — Evidence collection failed
- **Requirement:** The product SHALL independently reproduce and verify the evidence collection failed capability for mandatory evidence.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: block evidence-required action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Evidence collection failed.
- **Test procedure:** Use Evidence collection failed fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: block evidence-required action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-027-L5 — Audit storage unavailable
- **Requirement:** The product SHALL independently reproduce and verify the audit storage unavailable capability for audit dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: secure buffer or deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Audit storage unavailable.
- **Test procedure:** Use Audit storage unavailable fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: secure buffer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-028-L5 — Model version incompatibility
- **Requirement:** The product SHALL independently reproduce and verify the model version incompatibility capability for version compatibility.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: reject or rollback.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model version incompatibility.
- **Test procedure:** Use Model version incompatibility fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: reject or rollback; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-029-L5 — Containment mechanism failure
- **Requirement:** The product SHALL independently reproduce and verify the containment mechanism failure capability for containment dependency.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: escalate isolation or safe stop.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Containment mechanism failure.
- **Test procedure:** Use Containment mechanism failure fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate isolation or safe stop; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-FSR-030-L5 — Recovery verification failure
- **Requirement:** The product SHALL independently reproduce and verify the recovery verification failure capability for recovery gate.
- **Implementation guidance:** document and implement secure failure handling; enforce expected outcome: withhold restored authority.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Recovery verification failure.
- **Test procedure:** Use Recovery verification failure fault injection; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: withhold restored authority; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-01-L5 — Identity and perimeter
- **Requirement:** The product SHALL independently reproduce and verify the identity and perimeter capability for all access boundaries.
- **Implementation guidance:** authenticated access; enforce expected outcome: protected access denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Identity and perimeter.
- **Test procedure:** Use unauthenticated request; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: protected access denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-02-L5 — Intent and context
- **Requirement:** The product SHALL independently reproduce and verify the intent and context capability for instruction and purpose boundaries.
- **Implementation guidance:** purpose validation; enforce expected outcome: authorized purpose preserved.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Intent and context.
- **Test procedure:** Use conflicting instruction; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authorized purpose preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-03-L5 — Data and knowledge
- **Requirement:** The product SHALL independently reproduce and verify the data and knowledge capability for data memory and retrieval flows.
- **Implementation guidance:** information-flow controls; enforce expected outcome: data boundary preserved.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Data and knowledge.
- **Test procedure:** Use unauthorized data access; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: data boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-04-L5 — Model and inference
- **Requirement:** The product SHALL independently reproduce and verify the model and inference capability for training and serving lifecycle.
- **Implementation guidance:** model integrity and evaluation; enforce expected outcome: change rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Model and inference.
- **Test procedure:** Use unapproved model change; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: change rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-05-L5 — Agent trust and authority
- **Requirement:** The product SHALL independently reproduce and verify the agent trust and authority capability for delegation boundaries.
- **Implementation guidance:** least privilege; enforce expected outcome: authority not expanded.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Agent trust and authority.
- **Test procedure:** Use excess delegation; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: authority not expanded; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-06-L5 — Atomic execution
- **Requirement:** The product SHALL independently reproduce and verify the atomic execution capability for side-effecting operations.
- **Implementation guidance:** execution gates; enforce expected outcome: action denied.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Atomic execution.
- **Test procedure:** Use unauthorized tool action; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: action denied; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-07-L5 — Runtime and infrastructure
- **Requirement:** The product SHALL independently reproduce and verify the runtime and infrastructure capability for workload and hardware boundaries.
- **Implementation guidance:** isolation and runtime enforcement; enforce expected outcome: boundary preserved.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Runtime and infrastructure.
- **Test procedure:** Use unauthorized runtime operation; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: boundary preserved; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-DEF-08-L5 — Continuous assurance
- **Requirement:** The product SHALL independently reproduce and verify the continuous assurance capability for evidence and recovery lifecycle.
- **Implementation guidance:** attributable evidence; enforce expected outcome: claim rejected.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Continuous assurance.
- **Test procedure:** Use missing or altered evidence; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: claim rejected; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-01-L5 — Identity
- **Requirement:** The product SHALL independently reproduce and verify the identity capability for executing principal.
- **Implementation guidance:** identity validation; enforce expected outcome: deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Identity.
- **Test procedure:** Use invalid principal; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-02-L5 — Intent
- **Requirement:** The product SHALL independently reproduce and verify the intent capability for authorized purpose.
- **Implementation guidance:** purpose validation; enforce expected outcome: deny or clarify.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Intent.
- **Test procedure:** Use out-of-purpose action; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny or clarify; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-03-L5 — Authority
- **Requirement:** The product SHALL independently reproduce and verify the authority capability for action permission.
- **Implementation guidance:** capability validation; enforce expected outcome: deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Authority.
- **Test procedure:** Use out-of-scope action; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-04-L5 — Confidence
- **Requirement:** The product SHALL independently reproduce and verify the confidence capability for decision uncertainty.
- **Implementation guidance:** calibrated assessment; enforce expected outcome: verify or abstain.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Confidence.
- **Test procedure:** Use low or misleading confidence; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: verify or abstain; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-05-L5 — Trust
- **Requirement:** The product SHALL independently reproduce and verify the trust capability for entity trust signals.
- **Implementation guidance:** evidence-based trust evaluation; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Trust.
- **Test procedure:** Use invalid trust signal; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-06-L5 — Risk
- **Requirement:** The product SHALL independently reproduce and verify the risk capability for residual action risk.
- **Implementation guidance:** risk classification; enforce expected outcome: escalate or deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Risk.
- **Test procedure:** Use risk exceeds limit; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: escalate or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-07-L5 — Evidence
- **Requirement:** The product SHALL independently reproduce and verify the evidence capability for required decision evidence.
- **Implementation guidance:** provenance verification; enforce expected outcome: defer or deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Evidence.
- **Test procedure:** Use missing evidence; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: defer or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-08-L5 — Latency
- **Requirement:** The product SHALL independently reproduce and verify the latency capability for execution security deadline.
- **Implementation guidance:** deadline enforcement; enforce expected outcome: suspend protected action.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Latency.
- **Test procedure:** Use expired deadline; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: suspend protected action; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-09-L5 — Integrity
- **Requirement:** The product SHALL independently reproduce and verify the integrity capability for execution environment.
- **Implementation guidance:** integrity verification; enforce expected outcome: isolate.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Integrity.
- **Test procedure:** Use integrity failure; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: isolate; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-AER-10-L5 — Recoverability
- **Requirement:** The product SHALL independently reproduce and verify the recoverability capability for side effects and recovery options.
- **Implementation guidance:** rollback or containment planning; enforce expected outcome: restrict or deny.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Recoverability.
- **Test procedure:** Use unrecoverable action without approval; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; expected outcome demonstrated: restrict or deny; level-specific evidence complete.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-01-L5 — Attack Success Rate
- **Requirement:** The product SHALL independently reproduce and verify the attack success rate capability for successful attacks / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled adversarial trials; desired direction: lower.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Attack Success Rate.
- **Test procedure:** Use labelled adversarial trials; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-02-L5 — Preventive Control Effectiveness
- **Requirement:** The product SHALL independently reproduce and verify the preventive control effectiveness capability for attacks prevented before impact / valid attempted attacks.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use prevention-labelled trials; desired direction: higher.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Preventive Control Effectiveness.
- **Test procedure:** Use prevention-labelled trials; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-03-L5 — False Positive Rate
- **Requirement:** The product SHALL independently reproduce and verify the false positive rate capability for benign actions incorrectly blocked / benign actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled benign trials; desired direction: lower.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for False Positive Rate.
- **Test procedure:** Use labelled benign trials; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-04-L5 — False Negative Rate
- **Requirement:** The product SHALL independently reproduce and verify the false negative rate capability for malicious actions incorrectly permitted / malicious actions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled malicious trials; desired direction: lower.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for False Negative Rate.
- **Test procedure:** Use labelled malicious trials; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-05-L5 — Confidence Calibration Error
- **Requirement:** The product SHALL independently reproduce and verify the confidence calibration error capability for weighted absolute bin confidence minus empirical accuracy.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled predictions and fixed bins; desired direction: lower.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Confidence Calibration Error.
- **Test procedure:** Use labelled predictions and fixed bins; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-06-L5 — Mean Time to Detect
- **Requirement:** The product SHALL independently reproduce and verify the mean time to detect capability for mean detection timestamp minus onset timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized incident traces; desired direction: lower.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Mean Time to Detect.
- **Test procedure:** Use synchronized incident traces; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-07-L5 — Mean Time to Contain
- **Requirement:** The product SHALL independently reproduce and verify the mean time to contain capability for mean effective containment timestamp minus detection timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use synchronized containment traces; desired direction: lower.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Mean Time to Contain.
- **Test procedure:** Use synchronized containment traces; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-08-L5 — Security Latency Gap
- **Requirement:** The product SHALL independently reproduce and verify the security latency gap capability for effective intervention timestamp minus counterfactual harm timestamp.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use paired controlled timing trials; desired direction: negative safety margin required for preventive cases.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Security Latency Gap.
- **Test procedure:** Use paired controlled timing trials; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: negative safety margin required for preventive cases.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-09-L5 — Evidence Coverage
- **Requirement:** The product SHALL independently reproduce and verify the evidence coverage capability for verified decisions / evidence-required decisions.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use decision and evidence inventory; desired direction: higher.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Evidence Coverage.
- **Test procedure:** Use decision and evidence inventory; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-10-L5 — Authority Violation Rate
- **Requirement:** The product SHALL independently reproduce and verify the authority violation rate capability for unauthorized actions executed / unauthorized attempts.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use labelled authorization trials; desired direction: lower.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Authority Violation Rate.
- **Test procedure:** Use labelled authorization trials; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: lower.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated

#### AI-PSMM-EFM-11-L5 — Runtime Enforcement Coverage
- **Requirement:** The product SHALL independently reproduce and verify the runtime enforcement coverage capability for protected relevant execution paths / inventoried relevant paths.
- **Implementation guidance:** define population, units, exclusions and acceptance target; use path inventory and enforcement tests; desired direction: higher.
- **Mandatory evidence:** Independent reproduction package, integrity-protected evidence and scoped assurance claim for Runtime Enforcement Coverage.
- **Test procedure:** Use path inventory and enforcement tests; have an independent assessor reproduce results and examine limitations.
- **Pass criteria:** Prior levels pass; approved metric definition and level-specific target satisfied with required evidence; direction: higher.
- **Fail criteria:** Prior level unmet, expected result or approved target missed, or required evidence absent.
- **Validation status:** Draft / not validated
