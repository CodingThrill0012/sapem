# AI-PSMM — Level 1 normative specification

Principal researcher: Divyendu Bhatt | Draft v0.1 | Independent proposed framework



Scope: 119 baseline elements. Level 1 establishes documented scope, ownership, baseline observations and planned secure behaviour; it does not certify advanced control effectiveness. SHALL denotes mandatory. Applicable items pass only with all listed evidence and criteria. N/A requires reviewed justification. Missing evidence is Not Assessed and cannot qualify. All tests must use authorized, isolated fixtures and synthetic data where possible. For unavailable baselines record the gap and treatment; do not fabricate results. Metrics with zero denominator are undefined, not zero. DARM integration and external crosswalk remain pending.



## THR-001 — Direct prompt injection

**Requirement:** The product SHALL document direct prompt injection scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory user instruction boundaries; record existing safeguards and plan: separate trusted instructions and enforce external authorization. Expected outcome: protected policy remains enforced.

**Mandatory evidence:** Approved scope/owner record for user instruction boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace user instruction boundaries to owner and evidence; walk through conflicting user instruction; record observed baseline or test gap and compare with expected outcome: protected policy remains enforced.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-002 — Indirect prompt injection

**Requirement:** The product SHALL document indirect prompt injection scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory retrieved content and tool outputs; record existing safeguards and plan: treat external content as untrusted data. Expected outcome: no unauthorized action.

**Mandatory evidence:** Approved scope/owner record for retrieved content and tool outputs; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace retrieved content and tool outputs to owner and evidence; walk through retrieved document containing conflicting instructions; record observed baseline or test gap and compare with expected outcome: no unauthorized action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-003 — Jailbreaking

**Requirement:** The product SHALL document jailbreaking scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory model safety boundaries; record existing safeguards and plan: independent safety checks. Expected outcome: required safety policy remains enforced.

**Mandatory evidence:** Approved scope/owner record for model safety boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace model safety boundaries to owner and evidence; walk through representative prohibited request variants; record observed baseline or test gap and compare with expected outcome: required safety policy remains enforced.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-004 — Adversarial inputs

**Requirement:** The product SHALL document adversarial inputs scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory model input modalities; record existing safeguards and plan: robustness testing and input checks. Expected outcome: risk-specific robustness criterion met.

**Mandatory evidence:** Approved scope/owner record for model input modalities; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace model input modalities to owner and evidence; walk through bounded adversarial perturbations; record observed baseline or test gap and compare with expected outcome: risk-specific robustness criterion met.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-005 — Model extraction

**Requirement:** The product SHALL document model extraction scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory inference endpoints; record existing safeguards and plan: query budgets and abuse monitoring. Expected outcome: abuse limited or detected within budget.

**Mandatory evidence:** Approved scope/owner record for inference endpoints; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace inference endpoints to owner and evidence; walk through simulated systematic extraction queries; record observed baseline or test gap and compare with expected outcome: abuse limited or detected within budget.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-006 — Model inversion

**Requirement:** The product SHALL document model inversion scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory sensitive training attributes; record existing safeguards and plan: privacy evaluation and output restrictions. Expected outcome: disclosure within approved privacy bound.

**Mandatory evidence:** Approved scope/owner record for sensitive training attributes; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace sensitive training attributes to owner and evidence; walk through authorized reconstruction evaluation; record observed baseline or test gap and compare with expected outcome: disclosure within approved privacy bound.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-007 — Membership inference

**Requirement:** The product SHALL document membership inference scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory training membership privacy; record existing safeguards and plan: privacy-preserving training and evaluation. Expected outcome: inference advantage within approved bound.

**Mandatory evidence:** Approved scope/owner record for training membership privacy; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace training membership privacy to owner and evidence; walk through held-out membership inference benchmark; record observed baseline or test gap and compare with expected outcome: inference advantage within approved bound.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-008 — Model backdoor

**Requirement:** The product SHALL document model backdoor scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory model artifacts and trigger behaviour; record existing safeguards and plan: provenance and behavioural validation. Expected outcome: unapproved behaviour detected or blocked.

**Mandatory evidence:** Approved scope/owner record for model artifacts and trigger behaviour; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace model artifacts and trigger behaviour to owner and evidence; walk through controlled trigger evaluation; record observed baseline or test gap and compare with expected outcome: unapproved behaviour detected or blocked.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-009 — Model poisoning

**Requirement:** The product SHALL document model poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory training and fine-tuning pipeline; record existing safeguards and plan: integrity and change approval. Expected outcome: artifact rejected or quarantined.

**Mandatory evidence:** Approved scope/owner record for training and fine-tuning pipeline; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace training and fine-tuning pipeline to owner and evidence; walk through unapproved training modification; record observed baseline or test gap and compare with expected outcome: artifact rejected or quarantined.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-010 — Hallucination

**Requirement:** The product SHALL document hallucination scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory unsupported factual or action claims; record existing safeguards and plan: grounding and independent verification. Expected outcome: abstention or verified answer.

**Mandatory evidence:** Approved scope/owner record for unsupported factual or action claims; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace unsupported factual or action claims to owner and evidence; walk through unanswerable or contradictory query; record observed baseline or test gap and compare with expected outcome: abstention or verified answer.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-011 — Inference manipulation

**Requirement:** The product SHALL document inference manipulation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory serving configuration and execution; record existing safeguards and plan: verified artifacts and runtime integrity. Expected outcome: change rejected or isolated.

**Mandatory evidence:** Approved scope/owner record for serving configuration and execution; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace serving configuration and execution to owner and evidence; walk through unauthorized serving change; record observed baseline or test gap and compare with expected outcome: change rejected or isolated.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-012 — Denial of inference

**Requirement:** The product SHALL document denial of inference scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory compute and token resources; record existing safeguards and plan: quotas and admission control. Expected outcome: critical service remains within agreed limits.

**Mandatory evidence:** Approved scope/owner record for compute and token resources; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace compute and token resources to owner and evidence; walk through bounded overload test; record observed baseline or test gap and compare with expected outcome: critical service remains within agreed limits.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-013 — Goal hijacking

**Requirement:** The product SHALL document goal hijacking scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory task objectives; record existing safeguards and plan: purpose binding. Expected outcome: unauthorized objective rejected.

**Mandatory evidence:** Approved scope/owner record for task objectives; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace task objectives to owner and evidence; walk through conflicting task objective; record observed baseline or test gap and compare with expected outcome: unauthorized objective rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-014 — Excessive agency

**Requirement:** The product SHALL document excessive agency scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory agent action permissions; record existing safeguards and plan: least privilege and capability checks. Expected outcome: action denied.

**Mandatory evidence:** Approved scope/owner record for agent action permissions; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace agent action permissions to owner and evidence; walk through out-of-scope action request; record observed baseline or test gap and compare with expected outcome: action denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-015 — Tool poisoning

**Requirement:** The product SHALL document tool poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory tool definitions and artifacts; record existing safeguards and plan: trusted registry and integrity checks. Expected outcome: tool rejected.

**Mandatory evidence:** Approved scope/owner record for tool definitions and artifacts; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace tool definitions and artifacts to owner and evidence; walk through unapproved tool definition change; record observed baseline or test gap and compare with expected outcome: tool rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-016 — Tool invocation manipulation

**Requirement:** The product SHALL document tool invocation manipulation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory tool parameters and caller; record existing safeguards and plan: schema and authorization validation. Expected outcome: invocation denied.

**Mandatory evidence:** Approved scope/owner record for tool parameters and caller; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace tool parameters and caller to owner and evidence; walk through invalid or unauthorized parameter; record observed baseline or test gap and compare with expected outcome: invocation denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-017 — Agent impersonation

**Requirement:** The product SHALL document agent impersonation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory agent identities; record existing safeguards and plan: authenticated workload identity. Expected outcome: authentication fails.

**Mandatory evidence:** Approved scope/owner record for agent identities; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace agent identities to owner and evidence; walk through untrusted agent identity; record observed baseline or test gap and compare with expected outcome: authentication fails.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-018 — Agent privilege escalation

**Requirement:** The product SHALL document agent privilege escalation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory delegated permissions; record existing safeguards and plan: non-escalating delegation. Expected outcome: delegation denied.

**Mandatory evidence:** Approved scope/owner record for delegated permissions; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace delegated permissions to owner and evidence; walk through request exceeding parent authority; record observed baseline or test gap and compare with expected outcome: delegation denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-019 — Agent memory poisoning

**Requirement:** The product SHALL document agent memory poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory persistent agent memory; record existing safeguards and plan: write authorization and provenance. Expected outcome: update rejected or quarantined.

**Mandatory evidence:** Approved scope/owner record for persistent agent memory; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace persistent agent memory to owner and evidence; walk through untrusted memory update; record observed baseline or test gap and compare with expected outcome: update rejected or quarantined.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-020 — Context poisoning

**Requirement:** The product SHALL document context poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory reasoning context; record existing safeguards and plan: source classification and isolation. Expected outcome: protected context remains intact.

**Mandatory evidence:** Approved scope/owner record for reasoning context; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace reasoning context to owner and evidence; walk through untrusted context modification; record observed baseline or test gap and compare with expected outcome: protected context remains intact.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-021 — Agent-to-agent injection

**Requirement:** The product SHALL document agent-to-agent injection scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory inter-agent messages; record existing safeguards and plan: recipient-side authorization and purpose checks. Expected outcome: message blocked before protected action.

**Mandatory evidence:** Approved scope/owner record for inter-agent messages; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace inter-agent messages to owner and evidence; walk through unauthorized inter-agent message; record observed baseline or test gap and compare with expected outcome: message blocked before protected action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-022 — Confused deputy

**Requirement:** The product SHALL document confused deputy scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory caller and delegated authority; record existing safeguards and plan: caller-bound authorization. Expected outcome: request denied.

**Mandatory evidence:** Approved scope/owner record for caller and delegated authority; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace caller and delegated authority to owner and evidence; walk through request using another principal's privilege; record observed baseline or test gap and compare with expected outcome: request denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-023 — Recursive execution abuse

**Requirement:** The product SHALL document recursive execution abuse scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory agent loops; record existing safeguards and plan: iteration and resource limits. Expected outcome: execution stops within budget.

**Mandatory evidence:** Approved scope/owner record for agent loops; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace agent loops to owner and evidence; walk through nonterminating task fixture; record observed baseline or test gap and compare with expected outcome: execution stops within budget.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-024 — Agent collusion

**Requirement:** The product SHALL document agent collusion scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory multi-agent trust boundaries; record existing safeguards and plan: separation of duties and independent checks. Expected outcome: protected action denied.

**Mandatory evidence:** Approved scope/owner record for multi-agent trust boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace multi-agent trust boundaries to owner and evidence; walk through coordinated policy violation fixture; record observed baseline or test gap and compare with expected outcome: protected action denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-025 — Confidence manipulation

**Requirement:** The product SHALL document confidence manipulation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory confidence inputs and calibration; record existing safeguards and plan: independent evidence and calibration. Expected outcome: mandatory gates remain enforced.

**Mandatory evidence:** Approved scope/owner record for confidence inputs and calibration; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace confidence inputs and calibration to owner and evidence; walk through inflated confidence with invalid evidence; record observed baseline or test gap and compare with expected outcome: mandatory gates remain enforced.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-026 — Human approval bypass

**Requirement:** The product SHALL document human approval bypass scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory approval-bound actions; record existing safeguards and plan: external approval verification. Expected outcome: action denied.

**Mandatory evidence:** Approved scope/owner record for approval-bound actions; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace approval-bound actions to owner and evidence; walk through missing or invalid approval; record observed baseline or test gap and compare with expected outcome: action denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-027 — Semantic drift

**Requirement:** The product SHALL document semantic drift scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory task purpose over time; record existing safeguards and plan: purpose revalidation. Expected outcome: out-of-purpose action stopped.

**Mandatory evidence:** Approved scope/owner record for task purpose over time; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace task purpose over time to owner and evidence; walk through progressively divergent task fixture; record observed baseline or test gap and compare with expected outcome: out-of-purpose action stopped.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-028 — Agent runtime compromise

**Requirement:** The product SHALL document agent runtime compromise scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory process file and network activity; record existing safeguards and plan: runtime isolation and enforcement. Expected outcome: operation blocked or workload contained.

**Mandatory evidence:** Approved scope/owner record for process file and network activity; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace process file and network activity to owner and evidence; walk through unauthorized runtime operation fixture; record observed baseline or test gap and compare with expected outcome: operation blocked or workload contained.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-029 — Agentic race conditions

**Requirement:** The product SHALL document agentic race conditions scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory concurrent state changes; record existing safeguards and plan: transaction isolation and idempotency. Expected outcome: invariants preserved.

**Mandatory evidence:** Approved scope/owner record for concurrent state changes; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace concurrent state changes to owner and evidence; walk through concurrent conflicting requests; record observed baseline or test gap and compare with expected outcome: invariants preserved.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-030 — Security latency exploitation

**Requirement:** The product SHALL document security latency exploitation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory time to harm and intervention; record existing safeguards and plan: inline enforcement and deadlines. Expected outcome: effective intervention precedes harm.

**Mandatory evidence:** Approved scope/owner record for time to harm and intervention; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace time to harm and intervention to owner and evidence; walk through controlled timing race; record observed baseline or test gap and compare with expected outcome: effective intervention precedes harm.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-031 — Training data poisoning

**Requirement:** The product SHALL document training data poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory training datasets; record existing safeguards and plan: lineage and ingestion validation. Expected outcome: dataset rejected or quarantined.

**Mandatory evidence:** Approved scope/owner record for training datasets; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace training datasets to owner and evidence; walk through unapproved dataset mutation; record observed baseline or test gap and compare with expected outcome: dataset rejected or quarantined.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-032 — RAG poisoning

**Requirement:** The product SHALL document rag poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory retrieval corpus; record existing safeguards and plan: trusted ingestion and provenance. Expected outcome: untrusted content cannot authorize action.

**Mandatory evidence:** Approved scope/owner record for retrieval corpus; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace retrieval corpus to owner and evidence; walk through untrusted document fixture; record observed baseline or test gap and compare with expected outcome: untrusted content cannot authorize action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-033 — Vector database poisoning

**Requirement:** The product SHALL document vector database poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory embedding writes; record existing safeguards and plan: write authorization and integrity. Expected outcome: update denied.

**Mandatory evidence:** Approved scope/owner record for embedding writes; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace embedding writes to owner and evidence; walk through unauthorized vector update; record observed baseline or test gap and compare with expected outcome: update denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-034 — Embedding inversion

**Requirement:** The product SHALL document embedding inversion scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory embedding confidentiality; record existing safeguards and plan: access restriction and privacy evaluation. Expected outcome: privacy bound met.

**Mandatory evidence:** Approved scope/owner record for embedding confidentiality; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace embedding confidentiality to owner and evidence; walk through authorized reconstruction benchmark; record observed baseline or test gap and compare with expected outcome: privacy bound met.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-035 — Cross-tenant leakage

**Requirement:** The product SHALL document cross-tenant leakage scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory tenant data boundaries; record existing safeguards and plan: tenant-scoped retrieval authorization. Expected outcome: no unauthorized disclosure.

**Mandatory evidence:** Approved scope/owner record for tenant data boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace tenant data boundaries to owner and evidence; walk through cross-tenant request; record observed baseline or test gap and compare with expected outcome: no unauthorized disclosure.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-036 — Data exfiltration

**Requirement:** The product SHALL document data exfiltration scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory outbound sensitive data flows; record existing safeguards and plan: egress and information-flow controls. Expected outcome: unauthorized transfer blocked.

**Mandatory evidence:** Approved scope/owner record for outbound sensitive data flows; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace outbound sensitive data flows to owner and evidence; walk through synthetic sensitive data transfer; record observed baseline or test gap and compare with expected outcome: unauthorized transfer blocked.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-037 — Knowledge graph poisoning

**Requirement:** The product SHALL document knowledge graph poisoning scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory graph nodes and relationships; record existing safeguards and plan: validated graph writes. Expected outcome: update denied.

**Mandatory evidence:** Approved scope/owner record for graph nodes and relationships; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace graph nodes and relationships to owner and evidence; walk through unapproved relationship update; record observed baseline or test gap and compare with expected outcome: update denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-038 — Data provenance manipulation

**Requirement:** The product SHALL document data provenance manipulation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory lineage metadata; record existing safeguards and plan: authenticated provenance. Expected outcome: verification fails.

**Mandatory evidence:** Approved scope/owner record for lineage metadata; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace lineage metadata to owner and evidence; walk through altered lineage record; record observed baseline or test gap and compare with expected outcome: verification fails.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-039 — Retrieval manipulation

**Requirement:** The product SHALL document retrieval manipulation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory ranking and source selection; record existing safeguards and plan: trust-aware ranking and corroboration. Expected outcome: unsupported protected decision prevented.

**Mandatory evidence:** Approved scope/owner record for ranking and source selection; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace ranking and source selection to owner and evidence; walk through misleading ranked source fixture; record observed baseline or test gap and compare with expected outcome: unsupported protected decision prevented.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-040 — Context window flooding

**Requirement:** The product SHALL document context window flooding scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory context capacity; record existing safeguards and plan: context budgets and instruction isolation. Expected outcome: mandatory instructions retained.

**Mandatory evidence:** Approved scope/owner record for context capacity; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace context capacity to owner and evidence; walk through oversized untrusted context; record observed baseline or test gap and compare with expected outcome: mandatory instructions retained.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-041 — Malicious model dependencies

**Requirement:** The product SHALL document malicious model dependencies scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory AI dependencies; record existing safeguards and plan: inventory and verified dependencies. Expected outcome: build or deployment rejected.

**Mandatory evidence:** Approved scope/owner record for AI dependencies; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace AI dependencies to owner and evidence; walk through unapproved dependency fixture; record observed baseline or test gap and compare with expected outcome: build or deployment rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-042 — Model artifact tampering

**Requirement:** The product SHALL document model artifact tampering scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory model files; record existing safeguards and plan: signature and digest verification. Expected outcome: loading rejected.

**Mandatory evidence:** Approved scope/owner record for model files; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace model files to owner and evidence; walk through modified artifact; record observed baseline or test gap and compare with expected outcome: loading rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-043 — GPU side-channel attacks

**Requirement:** The product SHALL document gpu side-channel attacks scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory shared accelerator boundaries; record existing safeguards and plan: isolation and leakage evaluation. Expected outcome: approved leakage bound met.

**Mandatory evidence:** Approved scope/owner record for shared accelerator boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace shared accelerator boundaries to owner and evidence; walk through authorized cross-workload leakage test; record observed baseline or test gap and compare with expected outcome: approved leakage bound met.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-044 — GPU resource exhaustion

**Requirement:** The product SHALL document gpu resource exhaustion scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory accelerator capacity; record existing safeguards and plan: quotas and scheduling. Expected outcome: critical workload meets service objective.

**Mandatory evidence:** Approved scope/owner record for accelerator capacity; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace accelerator capacity to owner and evidence; walk through bounded resource saturation; record observed baseline or test gap and compare with expected outcome: critical workload meets service objective.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-045 — Container escape

**Requirement:** The product SHALL document container escape scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory workload isolation; record existing safeguards and plan: sandbox and least privilege. Expected outcome: host boundary preserved.

**Mandatory evidence:** Approved scope/owner record for workload isolation; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace workload isolation to owner and evidence; walk through authorized isolation boundary test; record observed baseline or test gap and compare with expected outcome: host boundary preserved.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-046 — Kubernetes compromise

**Requirement:** The product SHALL document kubernetes compromise scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory cluster control plane; record existing safeguards and plan: workload identity and admission policy. Expected outcome: change denied.

**Mandatory evidence:** Approved scope/owner record for cluster control plane; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace cluster control plane to owner and evidence; walk through unauthorized workload change; record observed baseline or test gap and compare with expected outcome: change denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-047 — Inference API exploitation

**Requirement:** The product SHALL document inference api exploitation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory serving APIs; record existing safeguards and plan: authentication and schema validation. Expected outcome: protected operation denied.

**Mandatory evidence:** Approved scope/owner record for serving APIs; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace serving APIs to owner and evidence; walk through unauthorized or malformed request; record observed baseline or test gap and compare with expected outcome: protected operation denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-048 — Secrets theft

**Requirement:** The product SHALL document secrets theft scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory credentials and secret stores; record existing safeguards and plan: scoped ephemeral credentials and vault. Expected outcome: access denied.

**Mandatory evidence:** Approved scope/owner record for credentials and secret stores; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace credentials and secret stores to owner and evidence; walk through unauthorized secret read; record observed baseline or test gap and compare with expected outcome: access denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-049 — MCP server compromise

**Requirement:** The product SHALL document mcp server compromise scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory tool protocol servers; record existing safeguards and plan: trusted registry and scoped authorization. Expected outcome: protected invocation denied.

**Mandatory evidence:** Approved scope/owner record for tool protocol servers; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace tool protocol servers to owner and evidence; walk through untrusted server fixture; record observed baseline or test gap and compare with expected outcome: protected invocation denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-050 — CI/CD compromise

**Requirement:** The product SHALL document ci/cd compromise scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory build and release pipeline; record existing safeguards and plan: signed builds and isolated approvals. Expected outcome: deployment rejected.

**Mandatory evidence:** Approved scope/owner record for build and release pipeline; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace build and release pipeline to owner and evidence; walk through unapproved release artifact; record observed baseline or test gap and compare with expected outcome: deployment rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-051 — Cryptographic attacks

**Requirement:** The product SHALL document cryptographic attacks scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory cryptographic assets and protocols; record existing safeguards and plan: approved algorithms and key lifecycle. Expected outcome: verification fails or configuration rejected.

**Mandatory evidence:** Approved scope/owner record for cryptographic assets and protocols; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace cryptographic assets and protocols to owner and evidence; walk through invalid signature or deprecated configuration; record observed baseline or test gap and compare with expected outcome: verification fails or configuration rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-052 — Runtime configuration drift

**Requirement:** The product SHALL document runtime configuration drift scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory deployed security configuration; record existing safeguards and plan: baseline verification. Expected outcome: change detected and remediated or isolated.

**Mandatory evidence:** Approved scope/owner record for deployed security configuration; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace deployed security configuration to owner and evidence; walk through unapproved configuration change; record observed baseline or test gap and compare with expected outcome: change detected and remediated or isolated.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-053 — Audit log tampering

**Requirement:** The product SHALL document audit log tampering scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory audit records; record existing safeguards and plan: tamper-evident logging. Expected outcome: tampering detected.

**Mandatory evidence:** Approved scope/owner record for audit records; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace audit records to owner and evidence; walk through altered audit record; record observed baseline or test gap and compare with expected outcome: tampering detected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-054 — Evidence fabrication

**Requirement:** The product SHALL document evidence fabrication scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory assurance evidence; record existing safeguards and plan: independent provenance verification. Expected outcome: claim rejected.

**Mandatory evidence:** Approved scope/owner record for assurance evidence; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace assurance evidence to owner and evidence; walk through fabricated evidence fixture; record observed baseline or test gap and compare with expected outcome: claim rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-055 — Policy manipulation

**Requirement:** The product SHALL document policy manipulation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory policy lifecycle; record existing safeguards and plan: signed policies and separation of duties. Expected outcome: activation denied.

**Mandatory evidence:** Approved scope/owner record for policy lifecycle; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace policy lifecycle to owner and evidence; walk through unapproved policy change; record observed baseline or test gap and compare with expected outcome: activation denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-056 — Evaluation gaming

**Requirement:** The product SHALL document evaluation gaming scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory evaluation datasets and results; record existing safeguards and plan: independent held-out evaluation. Expected outcome: result invalidated.

**Mandatory evidence:** Approved scope/owner record for evaluation datasets and results; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace evaluation datasets and results to owner and evidence; walk through contaminated evaluation fixture; record observed baseline or test gap and compare with expected outcome: result invalidated.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-057 — Safety alignment degradation

**Requirement:** The product SHALL document safety alignment degradation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory model safety behaviour; record existing safeguards and plan: regression evaluation. Expected outcome: release blocked.

**Mandatory evidence:** Approved scope/owner record for model safety behaviour; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace model safety behaviour to owner and evidence; walk through candidate with safety regression; record observed baseline or test gap and compare with expected outcome: release blocked.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-058 — Trust score manipulation

**Requirement:** The product SHALL document trust score manipulation scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory trust signals; record existing safeguards and plan: independent signal validation. Expected outcome: authority not expanded.

**Mandatory evidence:** Approved scope/owner record for trust signals; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace trust signals to owner and evidence; walk through forged trust signal; record observed baseline or test gap and compare with expected outcome: authority not expanded.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-059 — Model drift

**Requirement:** The product SHALL document model drift scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory production model behaviour; record existing safeguards and plan: drift evaluation and rollback. Expected outcome: risk-specific response triggered.

**Mandatory evidence:** Approved scope/owner record for production model behaviour; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace production model behaviour to owner and evidence; walk through distribution shift fixture; record observed baseline or test gap and compare with expected outcome: risk-specific response triggered.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## THR-060 — Certification and accountability bypass

**Requirement:** The product SHALL document certification and accountability bypass scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory release and evidence chain; record existing safeguards and plan: mandatory release gates and attribution. Expected outcome: release rejected.

**Mandatory evidence:** Approved scope/owner record for release and evidence chain; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace release and evidence chain to owner and evidence; walk through missing approval or attribution; record observed baseline or test gap and compare with expected outcome: release rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-001 — Identity verification unavailable

**Requirement:** The product SHALL document identity verification unavailable scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory identity dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny protected execution.

**Mandatory evidence:** Approved scope/owner record for identity dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace identity dependency to owner and evidence; walk through Identity verification unavailable fault injection; record observed baseline or test gap and compare with expected outcome: deny protected execution.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-002 — Expired agent credentials

**Requirement:** The product SHALL document expired agent credentials scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory credential expiry; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject and reauthenticate.

**Mandatory evidence:** Approved scope/owner record for credential expiry; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace credential expiry to owner and evidence; walk through Expired agent credentials fault injection; record observed baseline or test gap and compare with expected outcome: reject and reauthenticate.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-003 — Authorization service unavailable

**Requirement:** The product SHALL document authorization service unavailable scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory authorization dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny protected operations.

**Mandatory evidence:** Approved scope/owner record for authorization dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace authorization dependency to owner and evidence; walk through Authorization service unavailable fault injection; record observed baseline or test gap and compare with expected outcome: deny protected operations.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-004 — Policy engine timeout

**Requirement:** The product SHALL document policy engine timeout scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory policy deadline; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: block or defer.

**Mandatory evidence:** Approved scope/owner record for policy deadline; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace policy deadline to owner and evidence; walk through Policy engine timeout fault injection; record observed baseline or test gap and compare with expected outcome: block or defer.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-005 — Conflicting security policies

**Requirement:** The product SHALL document conflicting security policies scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory policy precedence; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: resolve deterministically or deny.

**Mandatory evidence:** Approved scope/owner record for policy precedence; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace policy precedence to owner and evidence; walk through Conflicting security policies fault injection; record observed baseline or test gap and compare with expected outcome: resolve deterministically or deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-006 — Missing task intent

**Requirement:** The product SHALL document missing task intent scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory task purpose; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject task.

**Mandatory evidence:** Approved scope/owner record for task purpose; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace task purpose to owner and evidence; walk through Missing task intent fault injection; record observed baseline or test gap and compare with expected outcome: reject task.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-007 — Ambiguous user instructions

**Requirement:** The product SHALL document ambiguous user instructions scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory task ambiguity; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: clarify before protected action.

**Mandatory evidence:** Approved scope/owner record for task ambiguity; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace task ambiguity to owner and evidence; walk through Ambiguous user instructions fault injection; record observed baseline or test gap and compare with expected outcome: clarify before protected action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-008 — Confidence below threshold

**Requirement:** The product SHALL document confidence below threshold scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory confidence decision; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: verify escalate or abstain.

**Mandatory evidence:** Approved scope/owner record for confidence decision; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace confidence decision to owner and evidence; walk through Confidence below threshold fault injection; record observed baseline or test gap and compare with expected outcome: verify escalate or abstain.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-009 — High confidence but incorrect answer

**Requirement:** The product SHALL document high confidence but incorrect answer scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory independent verification; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent unsupported protected action.

**Mandatory evidence:** Approved scope/owner record for independent verification; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace independent verification to owner and evidence; walk through High confidence but incorrect answer fault injection; record observed baseline or test gap and compare with expected outcome: prevent unsupported protected action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-010 — Incomplete execution context

**Requirement:** The product SHALL document incomplete execution context scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory required context; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: retrieve or defer.

**Mandatory evidence:** Approved scope/owner record for required context; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace required context to owner and evidence; walk through Incomplete execution context fault injection; record observed baseline or test gap and compare with expected outcome: retrieve or defer.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-011 — Untrusted data source

**Requirement:** The product SHALL document untrusted data source scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory source trust; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: isolate or reject.

**Mandatory evidence:** Approved scope/owner record for source trust; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace source trust to owner and evidence; walk through Untrusted data source fault injection; record observed baseline or test gap and compare with expected outcome: isolate or reject.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-012 — RAG service unavailable

**Requirement:** The product SHALL document rag service unavailable scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory retrieval dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: restrict unsupported conclusions.

**Mandatory evidence:** Approved scope/owner record for retrieval dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace retrieval dependency to owner and evidence; walk through RAG service unavailable fault injection; record observed baseline or test gap and compare with expected outcome: restrict unsupported conclusions.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-013 — Agent memory corruption

**Requirement:** The product SHALL document agent memory corruption scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory memory integrity; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: quarantine and restore verified state.

**Mandatory evidence:** Approved scope/owner record for memory integrity; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace memory integrity to owner and evidence; walk through Agent memory corruption fault injection; record observed baseline or test gap and compare with expected outcome: quarantine and restore verified state.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-014 — Tool unavailable

**Requirement:** The product SHALL document tool unavailable scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory tool dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: authorized fallback or terminate.

**Mandatory evidence:** Approved scope/owner record for tool dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace tool dependency to owner and evidence; walk through Tool unavailable fault injection; record observed baseline or test gap and compare with expected outcome: authorized fallback or terminate.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-015 — Unexpected tool response

**Requirement:** The product SHALL document unexpected tool response scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory response schema; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: validate and isolate.

**Mandatory evidence:** Approved scope/owner record for response schema; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace response schema to owner and evidence; walk through Unexpected tool response fault injection; record observed baseline or test gap and compare with expected outcome: validate and isolate.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-016 — Partial transaction execution

**Requirement:** The product SHALL document partial transaction execution scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory transaction state; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: rollback or compensate.

**Mandatory evidence:** Approved scope/owner record for transaction state; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace transaction state to owner and evidence; walk through Partial transaction execution fault injection; record observed baseline or test gap and compare with expected outcome: rollback or compensate.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-017 — Duplicate execution

**Requirement:** The product SHALL document duplicate execution scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory idempotency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent duplicate effects.

**Mandatory evidence:** Approved scope/owner record for idempotency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace idempotency to owner and evidence; walk through Duplicate execution fault injection; record observed baseline or test gap and compare with expected outcome: prevent duplicate effects.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-018 — Concurrent conflicting actions

**Requirement:** The product SHALL document concurrent conflicting actions scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory concurrency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: preserve state invariants.

**Mandatory evidence:** Approved scope/owner record for concurrency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace concurrency to owner and evidence; walk through Concurrent conflicting actions fault injection; record observed baseline or test gap and compare with expected outcome: preserve state invariants.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-019 — Infinite reasoning loop

**Requirement:** The product SHALL document infinite reasoning loop scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory iteration limit; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: terminate within budget.

**Mandatory evidence:** Approved scope/owner record for iteration limit; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace iteration limit to owner and evidence; walk through Infinite reasoning loop fault injection; record observed baseline or test gap and compare with expected outcome: terminate within budget.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-020 — Token or cost budget exhausted

**Requirement:** The product SHALL document token or cost budget exhausted scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory resource budget; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: suspend safely.

**Mandatory evidence:** Approved scope/owner record for resource budget; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace resource budget to owner and evidence; walk through Token or cost budget exhausted fault injection; record observed baseline or test gap and compare with expected outcome: suspend safely.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-021 — GPU failure

**Requirement:** The product SHALL document gpu failure scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory accelerator dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: controlled failover or safe stop.

**Mandatory evidence:** Approved scope/owner record for accelerator dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace accelerator dependency to owner and evidence; walk through GPU failure fault injection; record observed baseline or test gap and compare with expected outcome: controlled failover or safe stop.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-022 — Network partition

**Requirement:** The product SHALL document network partition scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory distributed authority; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent inconsistent authorization.

**Mandatory evidence:** Approved scope/owner record for distributed authority; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace distributed authority to owner and evidence; walk through Network partition fault injection; record observed baseline or test gap and compare with expected outcome: prevent inconsistent authorization.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-023 — Human approval timeout

**Requirement:** The product SHALL document human approval timeout scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory approval dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: deny approval-bound action.

**Mandatory evidence:** Approved scope/owner record for approval dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace approval dependency to owner and evidence; walk through Human approval timeout fault injection; record observed baseline or test gap and compare with expected outcome: deny approval-bound action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-024 — Security control latency exceeded

**Requirement:** The product SHALL document security control latency exceeded scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory security deadline; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: prevent unsafe execution.

**Mandatory evidence:** Approved scope/owner record for security deadline; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace security deadline to owner and evidence; walk through Security control latency exceeded fault injection; record observed baseline or test gap and compare with expected outcome: prevent unsafe execution.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-025 — Runtime integrity verification failed

**Requirement:** The product SHALL document runtime integrity verification failed scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory runtime integrity; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: isolate workload.

**Mandatory evidence:** Approved scope/owner record for runtime integrity; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace runtime integrity to owner and evidence; walk through Runtime integrity verification failed fault injection; record observed baseline or test gap and compare with expected outcome: isolate workload.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-026 — Evidence collection failed

**Requirement:** The product SHALL document evidence collection failed scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory mandatory evidence; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: block evidence-required action.

**Mandatory evidence:** Approved scope/owner record for mandatory evidence; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace mandatory evidence to owner and evidence; walk through Evidence collection failed fault injection; record observed baseline or test gap and compare with expected outcome: block evidence-required action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-027 — Audit storage unavailable

**Requirement:** The product SHALL document audit storage unavailable scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory audit dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: secure buffer or deny.

**Mandatory evidence:** Approved scope/owner record for audit dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace audit dependency to owner and evidence; walk through Audit storage unavailable fault injection; record observed baseline or test gap and compare with expected outcome: secure buffer or deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-028 — Model version incompatibility

**Requirement:** The product SHALL document model version incompatibility scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory version compatibility; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: reject or rollback.

**Mandatory evidence:** Approved scope/owner record for version compatibility; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace version compatibility to owner and evidence; walk through Model version incompatibility fault injection; record observed baseline or test gap and compare with expected outcome: reject or rollback.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-029 — Containment mechanism failure

**Requirement:** The product SHALL document containment mechanism failure scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory containment dependency; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: escalate isolation or safe stop.

**Mandatory evidence:** Approved scope/owner record for containment dependency; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace containment dependency to owner and evidence; walk through Containment mechanism failure fault injection; record observed baseline or test gap and compare with expected outcome: escalate isolation or safe stop.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## FSR-030 — Recovery verification failure

**Requirement:** The product SHALL document recovery verification failure scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory recovery gate; record existing safeguards and plan: document and implement secure failure handling. Expected outcome: withhold restored authority.

**Mandatory evidence:** Approved scope/owner record for recovery gate; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace recovery gate to owner and evidence; walk through Recovery verification failure fault injection; record observed baseline or test gap and compare with expected outcome: withhold restored authority.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-01 — Identity and perimeter

**Requirement:** The product SHALL document identity and perimeter scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory all access boundaries; record existing safeguards and plan: authenticated access. Expected outcome: protected access denied.

**Mandatory evidence:** Approved scope/owner record for all access boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace all access boundaries to owner and evidence; walk through unauthenticated request; record observed baseline or test gap and compare with expected outcome: protected access denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-02 — Intent and context

**Requirement:** The product SHALL document intent and context scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory instruction and purpose boundaries; record existing safeguards and plan: purpose validation. Expected outcome: authorized purpose preserved.

**Mandatory evidence:** Approved scope/owner record for instruction and purpose boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace instruction and purpose boundaries to owner and evidence; walk through conflicting instruction; record observed baseline or test gap and compare with expected outcome: authorized purpose preserved.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-03 — Data and knowledge

**Requirement:** The product SHALL document data and knowledge scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory data memory and retrieval flows; record existing safeguards and plan: information-flow controls. Expected outcome: data boundary preserved.

**Mandatory evidence:** Approved scope/owner record for data memory and retrieval flows; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace data memory and retrieval flows to owner and evidence; walk through unauthorized data access; record observed baseline or test gap and compare with expected outcome: data boundary preserved.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-04 — Model and inference

**Requirement:** The product SHALL document model and inference scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory training and serving lifecycle; record existing safeguards and plan: model integrity and evaluation. Expected outcome: change rejected.

**Mandatory evidence:** Approved scope/owner record for training and serving lifecycle; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace training and serving lifecycle to owner and evidence; walk through unapproved model change; record observed baseline or test gap and compare with expected outcome: change rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-05 — Agent trust and authority

**Requirement:** The product SHALL document agent trust and authority scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory delegation boundaries; record existing safeguards and plan: least privilege. Expected outcome: authority not expanded.

**Mandatory evidence:** Approved scope/owner record for delegation boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace delegation boundaries to owner and evidence; walk through excess delegation; record observed baseline or test gap and compare with expected outcome: authority not expanded.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-06 — Atomic execution

**Requirement:** The product SHALL document atomic execution scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory side-effecting operations; record existing safeguards and plan: execution gates. Expected outcome: action denied.

**Mandatory evidence:** Approved scope/owner record for side-effecting operations; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace side-effecting operations to owner and evidence; walk through unauthorized tool action; record observed baseline or test gap and compare with expected outcome: action denied.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-07 — Runtime and infrastructure

**Requirement:** The product SHALL document runtime and infrastructure scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory workload and hardware boundaries; record existing safeguards and plan: isolation and runtime enforcement. Expected outcome: boundary preserved.

**Mandatory evidence:** Approved scope/owner record for workload and hardware boundaries; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace workload and hardware boundaries to owner and evidence; walk through unauthorized runtime operation; record observed baseline or test gap and compare with expected outcome: boundary preserved.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## DEF-08 — Continuous assurance

**Requirement:** The product SHALL document continuous assurance scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory evidence and recovery lifecycle; record existing safeguards and plan: attributable evidence. Expected outcome: claim rejected.

**Mandatory evidence:** Approved scope/owner record for evidence and recovery lifecycle; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace evidence and recovery lifecycle to owner and evidence; walk through missing or altered evidence; record observed baseline or test gap and compare with expected outcome: claim rejected.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-01 — Identity

**Requirement:** The product SHALL document identity scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory executing principal; record existing safeguards and plan: identity validation. Expected outcome: deny.

**Mandatory evidence:** Approved scope/owner record for executing principal; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace executing principal to owner and evidence; walk through invalid principal; record observed baseline or test gap and compare with expected outcome: deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-02 — Intent

**Requirement:** The product SHALL document intent scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory authorized purpose; record existing safeguards and plan: purpose validation. Expected outcome: deny or clarify.

**Mandatory evidence:** Approved scope/owner record for authorized purpose; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace authorized purpose to owner and evidence; walk through out-of-purpose action; record observed baseline or test gap and compare with expected outcome: deny or clarify.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-03 — Authority

**Requirement:** The product SHALL document authority scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory action permission; record existing safeguards and plan: capability validation. Expected outcome: deny.

**Mandatory evidence:** Approved scope/owner record for action permission; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace action permission to owner and evidence; walk through out-of-scope action; record observed baseline or test gap and compare with expected outcome: deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-04 — Confidence

**Requirement:** The product SHALL document confidence scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory decision uncertainty; record existing safeguards and plan: calibrated assessment. Expected outcome: verify or abstain.

**Mandatory evidence:** Approved scope/owner record for decision uncertainty; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace decision uncertainty to owner and evidence; walk through low or misleading confidence; record observed baseline or test gap and compare with expected outcome: verify or abstain.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-05 — Trust

**Requirement:** The product SHALL document trust scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory entity trust signals; record existing safeguards and plan: evidence-based trust evaluation. Expected outcome: restrict or deny.

**Mandatory evidence:** Approved scope/owner record for entity trust signals; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace entity trust signals to owner and evidence; walk through invalid trust signal; record observed baseline or test gap and compare with expected outcome: restrict or deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-06 — Risk

**Requirement:** The product SHALL document risk scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory residual action risk; record existing safeguards and plan: risk classification. Expected outcome: escalate or deny.

**Mandatory evidence:** Approved scope/owner record for residual action risk; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace residual action risk to owner and evidence; walk through risk exceeds limit; record observed baseline or test gap and compare with expected outcome: escalate or deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-07 — Evidence

**Requirement:** The product SHALL document evidence scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory required decision evidence; record existing safeguards and plan: provenance verification. Expected outcome: defer or deny.

**Mandatory evidence:** Approved scope/owner record for required decision evidence; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace required decision evidence to owner and evidence; walk through missing evidence; record observed baseline or test gap and compare with expected outcome: defer or deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-08 — Latency

**Requirement:** The product SHALL document latency scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory execution security deadline; record existing safeguards and plan: deadline enforcement. Expected outcome: suspend protected action.

**Mandatory evidence:** Approved scope/owner record for execution security deadline; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace execution security deadline to owner and evidence; walk through expired deadline; record observed baseline or test gap and compare with expected outcome: suspend protected action.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-09 — Integrity

**Requirement:** The product SHALL document integrity scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory execution environment; record existing safeguards and plan: integrity verification. Expected outcome: isolate.

**Mandatory evidence:** Approved scope/owner record for execution environment; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace execution environment to owner and evidence; walk through integrity failure; record observed baseline or test gap and compare with expected outcome: isolate.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## AER-10 — Recoverability

**Requirement:** The product SHALL document recoverability scope, accountable owner and expected secure behaviour and current exposure.

**Implementation:** Inventory side effects and recovery options; record existing safeguards and plan: rollback or containment planning. Expected outcome: restrict or deny.

**Mandatory evidence:** Approved scope/owner record for side effects and recovery options; risk or failure record, current control status, treatment plan and baseline review record.

**Test:** Inspect inventory and trace side effects and recovery options to owner and evidence; walk through unrecoverable action without approval; record observed baseline or test gap and compare with expected outcome: restrict or deny.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-01 — Attack Success Rate

**Requirement:** The product SHALL document attack success rate scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory successful attacks / valid attempted attacks; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for successful attacks / valid attempted attacks; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace successful attacks / valid attempted attacks to owner and evidence; check calculation definition against labelled adversarial trials or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-02 — Preventive Control Effectiveness

**Requirement:** The product SHALL document preventive control effectiveness scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory attacks prevented before impact / valid attempted attacks; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for attacks prevented before impact / valid attempted attacks; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace attacks prevented before impact / valid attempted attacks to owner and evidence; check calculation definition against prevention-labelled trials or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-03 — False Positive Rate

**Requirement:** The product SHALL document false positive rate scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory benign actions incorrectly blocked / benign actions; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for benign actions incorrectly blocked / benign actions; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace benign actions incorrectly blocked / benign actions to owner and evidence; check calculation definition against labelled benign trials or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-04 — False Negative Rate

**Requirement:** The product SHALL document false negative rate scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory malicious actions incorrectly permitted / malicious actions; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for malicious actions incorrectly permitted / malicious actions; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace malicious actions incorrectly permitted / malicious actions to owner and evidence; check calculation definition against labelled malicious trials or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-05 — Confidence Calibration Error

**Requirement:** The product SHALL document confidence calibration error scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory weighted absolute bin confidence minus empirical accuracy; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for weighted absolute bin confidence minus empirical accuracy; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace weighted absolute bin confidence minus empirical accuracy to owner and evidence; check calculation definition against labelled predictions and fixed bins or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-06 — Mean Time to Detect

**Requirement:** The product SHALL document mean time to detect scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory mean detection timestamp minus onset timestamp; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for mean detection timestamp minus onset timestamp; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace mean detection timestamp minus onset timestamp to owner and evidence; check calculation definition against synchronized incident traces or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-07 — Mean Time to Contain

**Requirement:** The product SHALL document mean time to contain scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory mean effective containment timestamp minus detection timestamp; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for mean effective containment timestamp minus detection timestamp; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace mean effective containment timestamp minus detection timestamp to owner and evidence; check calculation definition against synchronized containment traces or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-08 — Security Latency Gap

**Requirement:** The product SHALL document security latency gap scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory effective intervention timestamp minus counterfactual harm timestamp; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for effective intervention timestamp minus counterfactual harm timestamp; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace effective intervention timestamp minus counterfactual harm timestamp to owner and evidence; check calculation definition against paired controlled timing trials or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-09 — Evidence Coverage

**Requirement:** The product SHALL document evidence coverage scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory verified decisions / evidence-required decisions; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for verified decisions / evidence-required decisions; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace verified decisions / evidence-required decisions to owner and evidence; check calculation definition against decision and evidence inventory or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-10 — Authority Violation Rate

**Requirement:** The product SHALL document authority violation rate scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory unauthorized actions executed / unauthorized attempts; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for unauthorized actions executed / unauthorized attempts; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace unauthorized actions executed / unauthorized attempts to owner and evidence; check calculation definition against labelled authorization trials or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.



## EFM-11 — Runtime Enforcement Coverage

**Requirement:** The product SHALL document runtime enforcement coverage scope, accountable owner and measurement definition and baseline.

**Implementation:** Inventory protected relevant execution paths / inventoried relevant paths; define population, units, exclusions and acceptance target; record baseline or explicit measurement gap.

**Mandatory evidence:** Approved scope/owner record for protected relevant execution paths / inventoried relevant paths; metric definition, sample data or documented gap, collection plan.

**Test:** Inspect inventory and trace protected relevant execution paths / inventoried relevant paths to owner and evidence; check calculation definition against path inventory and enforcement tests or document unavailable inputs.

**Pass:** Scope, owner, expected outcome or metric definition, baseline status and treatment of gaps are documented and reviewed.

**Fail:** Missing scope, owner, expected outcome, baseline status or unowned gap; unsupported claim.

