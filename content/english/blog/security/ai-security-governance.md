+++
date = '2026-12-27T18:15:00+10:00'
draft = false
title = 'AI Security and Governance: OWASP, NIST, ISO 42001 and the EU AI Act'
tags = ['AI Security', 'AI Governance', 'OWASP', 'LLM', 'NIST AI RMF', 'ISO 42001', 'EU AI Act', 'AI Agents']
summary = "Complete, source-verified playbook for securing and governing AI."
+++

---

This guide lists the work required to secure and govern AI systems, the evidence each task must produce and the framework that asks for it. It covers the OWASP Top 10 for LLM Applications 2026, the OWASP Top 10 for Agentic Applications 2026, the NIST AI Risk Management Framework, ISO/IEC 42001:2023, the amended EU AI Act and Colorado's SB26-189.

**Facts are current to 28 December 2026.** Statements about a framework or a law link to their source. Sections marked _Recommendation_ contain my own implementation advice, which no framework mandates in that exact form. This guide is not legal advice.

---

## What Changed in 2026

Guidance written before August 2026 is out of date in at least five places.

| Change                                                                                                                                                                                                            | Date            | What to do                                                                                        |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ------------------------------------------------------------------------------------------------- |
| [OWASP Top 10 for LLM Applications 2026](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10) replaced the 2025 edition                                                                                     | 4 August 2026   | Remap every control and finding. Eight of the ten IDs now point to a different risk.              |
| [EU AI Omnibus, Regulation (EU) 2026/1744](https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force) amended the AI Act                                                                              | 27 July 2026    | Replace the old high-risk date of 2 August 2026 with the two later dates in the EU section below. |
| [First harmonised AI Act standard, EN 18286:2026](https://digital-strategy.ec.europa.eu/en/library/first-harmonised-standard-supporting-ai-act-published-official-journal) was referenced in the Official Journal | 19 October 2026 | Use EN 18286, not ISO/IEC 42001, to claim presumption of conformity with Article 17.              |
| [ISO/IEC 27090:2026](https://www.iso.org/insights/ISO-27090-explained) was published                                                                                                                              | October 2026    | Use it as guidance on security threats to AI systems. It contains no certifiable requirements.    |
| [NIST released the draft SI RMF 2.0](https://www.nist.gov/itl/ai-risk-management-framework), the first update to the AI RMF                                                                                       | 9 December 2026 | Keep AI RMF 1.0 as the baseline. Review the draft and comment before 8 February 2027.             |

**The "SI" terminology.** NIST now writes "super intelligence (SI)" where it previously wrote "artificial intelligence (AI)". An executive order of 29 September 2026 [directed US executive departments and agencies](https://csrc.nist.gov/projects/cosais) to make that substitution. NIST states that previously issued documents have not been altered. The rename does not signal a different class of technology: the [SI RMF 2.0 draft](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf) calls itself the successor to the AI RMF. This guide uses "AI" except in NIST document titles.

---

## How the Frameworks Fit Together

Each framework answers a different question. None of them replaces another.

| Framework                             | Question it answers                                | Type                                | Certifiable                                 |
| ------------------------------------- | -------------------------------------------------- | ----------------------------------- | ------------------------------------------- |
| OWASP Top 10 for LLM Applications     | What goes wrong when a model is a component?       | Risk-awareness list                 | No                                          |
| OWASP Top 10 for Agentic Applications | What goes wrong when a model takes actions?        | Risk-awareness list                 | No                                          |
| OWASP AISVS 1.0                       | Which technical controls can I verify?             | Verification standard, levels L1–L3 | No certification scheme verified            |
| NIST AI RMF 1.0                       | How do I identify, measure and manage AI risk?     | Voluntary framework                 | No                                          |
| ISO/IEC 42001:2023                    | How do I run AI governance as a management system? | Management system standard          | Yes, by independent certification bodies    |
| EU AI Act                             | What does EU law require?                          | Regulation                          | Conformity assessment for high-risk systems |

The dependency runs in one direction: law and risk appetite set the requirements, the management system assigns them, the risk framework prioritises them and the security controls implement them.

```mermaid
flowchart TD
    L[Laws and contracts] --> G[ISO 42001 management system]
    A[Risk appetite] --> G
    G --> R[NIST AI RMF: govern, map, measure, manage]
    R --> O[OWASP LLM and Agentic Top 10]
    O --> V[AISVS verification and red teaming]
    V --> M[Monitoring and incidents]
    M -->|Findings| R
    M -->|Audit evidence| G
```

_Recommendation:_ build one control set and map it to every framework. Do not run one programme per framework, because the same inventory, risk assessment, test report and incident record satisfy several of them.

---

## Establish the Foundations First

Complete these six tasks before you write a detailed policy. Every later control depends on them.

### Build the AI Inventory

[NIST GOVERN 1.6](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) calls for mechanisms to inventory AI systems. You cannot classify, test or retire a system that nobody has recorded.

_Recommendation:_ record these fields for every system, including AI features inside purchased software and tools that employees adopted without approval.

| Field                 | Example value                                                  |
| --------------------- | -------------------------------------------------------------- |
| System ID and owner   | `AI-014`, Head of Claims                                       |
| Intended purpose      | Summarise claim documents for a human assessor                 |
| Your legal role       | Provider, deployer or both                                     |
| Model and version     | Supplier, model name, pinned version, hosting region           |
| Data classes          | Personal, health, financial, public                            |
| Affected people       | Customers, employees, applicants, children                     |
| Autonomy              | Answers only, proposes actions, acts with approval, acts alone |
| Tools and permissions | Every API the model can call and the scope it uses             |
| Untrusted inputs      | Email, web pages, uploads, tickets, tool output                |
| Risk tier             | Prohibited, high, limited or minimal                           |
| Status                | Pilot, production, retired                                     |
| Last test and review  | Dates and links to evidence                                    |

### Assign Accountable Owners

NIST GOVERN 2.3 makes executive leadership responsible for decisions about AI risk. ISO/IEC 42001 clause 5.3 covers roles, responsibilities and authorities.

_Recommendation:_ use this responsibility matrix as the starting point. R is responsible, A is accountable, C is consulted and I is informed.

| Activity                    | Executive sponsor | AI governance lead | System owner | Security | Legal and privacy | Internal audit |
| --------------------------- | ----------------- | ------------------ | ------------ | -------- | ----------------- | -------------- |
| AI policy and risk appetite | A                 | R                  | C            | C        | C                 | I              |
| Inventory                   | I                 | A                  | R            | C        | C                 | I              |
| Risk classification         | I                 | A                  | R            | C        | R                 | I              |
| Impact assessment           | I                 | C                  | A            | C        | R                 | I              |
| Threat model and red team   | I                 | C                  | A            | R        | I                 | I              |
| Release approval, high risk | A                 | R                  | R            | C        | C                 | I              |
| Incident response           | I                 | C                  | R            | A        | C                 | I              |
| Independent assurance       | I                 | C                  | C            | C        | C                 | A              |

### Classify Every System

Run this gate at intake and again whenever the purpose, model, data or permissions change.

1. Does the use match a prohibited practice in [Article 5 of the EU AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5)? If yes, stop the project.
2. Is the system a safety component of a product covered by Annex I, or is it such a product, and does that product need third-party conformity assessment? If yes, it is high-risk under [Article 6(1)](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6).
3. Is the use listed in Annex III? If yes, it is high-risk unless an Article 6(3) exemption applies. A system that profiles natural persons is always high-risk.
4. Does the system talk to people, generate synthetic content, recognise emotions or categorise people biometrically? If yes, apply the [Article 50](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) transparency duties.
5. Does it make or assist a decision about a Colorado consumer's employment, housing, lending, insurance, health care, education or government services? If yes, check SB26-189.
6. Does it combine untrusted input, sensitive data and the ability to act? If yes, treat it as security-critical regardless of its legal tier.

Steps 1 to 4 apply when the system falls within the scope of the EU AI Act. Record the answer and the reasoning. A provider that concludes that an Annex III system is not high-risk [must document that assessment](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-6) before placing it on the market.

### Set the Risk Appetite

_Recommendation:_ write limits that an engineer can test. "We take AI risk seriously" is not a limit. These are:

- No model output triggers a payment, deletion or external message without a deterministic authorisation check.
- No production credential appears in a prompt, a tool description or model-readable configuration.
- No high-risk system goes live with an open critical red-team finding.
- Every agent can be disabled within a stated number of minutes by a named on-call role.

### Publish the Policy Set

_Recommendation:_ publish six short documents and give each one an owner and a review date.

1. **AI policy:** principles, scope, risk appetite, roles and consequences.
2. **Acceptable use:** approved tools, prohibited data and how to request a new tool.
3. **AI development standard:** the technical controls in this guide.
4. **Third-party AI standard:** due diligence, contract terms and exit plans.
5. **AI impact assessment procedure:** triggers, template and approvers.
6. **AI incident procedure:** definitions, severity, containment and notification clocks.

### Train by Role

The amended [Article 4 of the EU AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4) requires providers and deployers to take measures to support the AI literacy of staff and others who operate AI systems on their behalf. The text states that this does not require a guarantee of any specific level of literacy for any individual. NIST GOVERN 2.2 asks for AI risk management training for personnel and partners.

_Recommendation:_ give all staff the acceptable-use rules, give developers the OWASP material, give reviewers training on automation bias and give executives the risk and legal duties. Keep attendance and assessment records.

---

## OWASP Top 10 for LLM Applications 2026

The [2026 edition](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final) is the first one tested against incident data. According to its [preface](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM00_Preface.md), the project collected 7,714 incidents and classified 6,639 of them. The community vote carries 75% of the ranking weight and the incident data carries 25%.

The preface states the design principle for the whole list: stop trying to build a model that cannot be fooled, and build the surrounding system so that nothing important breaks when the model is fooled.

| 2026 ID    | Risk                             | 2025 ID | Movement                                      |
| ---------- | -------------------------------- | ------- | --------------------------------------------- |
| LLM01:2026 | Prompt Injection                 | LLM01   | Unchanged, now covers cross-modal attacks     |
| LLM02:2026 | Sensitive Information Disclosure | LLM02   | Unchanged                                     |
| LLM03:2026 | Excessive Agency                 | LLM06   | Up three                                      |
| LLM04:2026 | Supply Chain                     | LLM03   | Down one                                      |
| LLM05:2026 | Data and Model Poisoning         | LLM04   | Down one, now covers fine-tuning subversion   |
| LLM06:2026 | Unbounded Consumption            | LLM10   | Up four                                       |
| LLM07:2026 | Misinformation                   | LLM09   | Up two                                        |
| LLM08:2026 | Hidden Context Exposure          | LLM07   | Down one, renamed from System Prompt Leakage  |
| LLM09:2026 | Vector and Embedding Weaknesses  | LLM08   | Down one                                      |
| LLM10:2026 | Improper Output Handling         | LLM05   | Down five, now covers insecure generated code |

**Always write the year in the ID.** `LLM05` means Improper Output Handling in 2025 and Data and Model Poisoning in 2026.

The subsections below summarise the OWASP mitigations. The _Verify_ line in each one is my recommended acceptance test.

### LLM01 Prompt Injection

**The risk.** Input changes the model's behaviour in ways the developer did not intend. The input can be a user message, a web page, an email, a retrieved document, a tool response, an image, audio or stored memory. Models process instructions and data as tokens in the same stream, so no equivalent to a parameterised SQL query exists.

**The key fact.** [OWASP states](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM01_PromptInjection.md) that no reliable prevention mechanism exists today. Filters reduce the success rate. Architecture limits the damage.

**What to do:**

- Hold credentials and state-changing capability in application code, never in the model. Route privileged calls through a deterministic policy engine.
- Apply the Rule of Two. Treat the combination of (A) untrusted input, (B) sensitive data and (C) state change or external communication as high-risk. Require human approval for every action when all three are present. Require a documented residual-risk assessment for A with B and for A with C.
- Show the reviewer the exact action, not a model-written summary of it.
- Validate output against a strict schema in application code. A schema-valid response can still carry a malicious payload.
- Label external content by provenance and pass it through a structurally separate channel.
- Filter text, images, audio and structured data, not only text.
- Strip invisible Unicode characters when content enters and when output is rendered.
- Treat writes to agent memory as privileged operations and log the prompt that caused them.
- Pin, sign and verify MCP servers and third-party tools, and audit their descriptions for hidden instructions.

**Verify:** give red teamers the full defence specification. OWASP cites research in which adaptive attacks succeeded more than 90% of the time against most of 12 recent defences that had near-zero static attack success.

### LLM02 Sensitive Information Disclosure

**The risk.** The system exposes personal, regulated or proprietary data through any channel. The [OWASP entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM02_SensitiveInformationDisclosure.md) counts tool arguments, reasoning traces, retrieved chunks, logs, embeddings and timing as output channels.

**What to do in every deployment:**

- Classify, deduplicate and scrub personal data before it enters training sets or indexes.
- Send only the fields the task needs to an external provider.
- Enforce document-level and chunk-level authorisation inside the index query, before retrieval.
- Never store secrets or regulated data in system prompts.
- Combine pattern matching, named-entity recognition and trained classifiers. Regular expressions fail on encoded and cross-lingual output.
- Set query budgets per user and per session on sensitive endpoints.
- Scrub logs and traces before they reach observability tools. Enforce no-train and no-retain settings technically.

**What to add for regulated or high-sensitivity systems:** differentially private training, restricted access to log-probabilities, redaction of reasoning traces, padding and batching of streamed tokens, partitioned caches and audit logs sent to the security monitoring platform.

**Verify:** log in as a user without access to a document, ask questions that only that document answers and confirm that neither the answer nor the retrieval trace contains its content.

> **Correction to the OWASP text.** The LLM02 entry says EU AI Act high-risk obligations apply from August 2026. The AI Omnibus moved that date before the OWASP edition was published. The [current Article 113](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113) sets 2 December 2027 and 2 August 2028.

### LLM03 Excessive Agency

**The risk.** The system performs a damaging action because it holds excessive functionality, excessive permissions or excessive autonomy. The [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM03_ExcessiveAgency.md) applies whatever caused the model to misbehave, including an ordinary hallucination.

**What to do:**

- Remove every tool the use case does not need. Remove trial tools that were left enabled.
- Replace open-ended tools such as "run a shell command" with narrow ones such as "write this file".
- Give each tool the minimum downstream permissions. A tool that reads products receives `SELECT` on one table.
- Execute in the context of the requesting user, and preserve that context across chained agents.
- Require human approval for high-impact actions.
- Enforce authorisation in code on every request. Never ask the model whether an action is allowed.
- Log tool use, limit its rate and add circuit breakers. OWASP classes these as damage limitation, not prevention.

**Verify:** attempt every forbidden action directly against the tool layer, without the model. Each attempt must fail.

### LLM04 Supply Chain

**The risk.** A model, dataset, adapter, package or conversion service is vulnerable, tampered with or not what it claims to be. The [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM04_SupplyChain.md) includes "slopsquatting", in which attackers register package names that coding assistants invent.

**What to do:**

- Vet suppliers, their terms and their privacy policies. Reassess when any of these change.
- Maintain a signed inventory that extends the software bill of materials to models, adapters and datasets. OWASP names CycloneDX ML-BOM as an option.
- Reference models by immutable digest, never by a mutable tag such as `latest`.
- Verify signatures and hashes before loading. A signature proves origin and integrity, not safety, so combine it with behavioural evaluation.
- Avoid unsafe serialisation formats such as Python pickle. Safer formats reduce the risk and do not remove it.
- Treat conversion, merge and quantisation as high-risk promotion points. Evaluate the quantised artefact that you deploy, not only the full-precision model.
- Confirm that every AI-suggested dependency exists and is the intended package.
- Track licences in the same inventory.

**Verify:** change one byte of a model file in staging and confirm that the deployment fails.

### LLM05 Data and Model Poisoning

**The risk.** Manipulated data or artefacts embed harmful behaviour into the system. The [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM05_DataModelPoisoning.md) cites research showing that 250 poisoned documents can compromise models from 600 million to 13 billion parameters, regardless of dataset size.

**What to do:**

- Track the lineage of datasets and models, and sign them.
- Validate all incoming data and vet data vendors.
- Version datasets so that you can roll back.
- Restrict who can write to training data, retrieval corpora and feedback loops.
- Require human oversight and rate limits for automated retraining.
- Monitor training loss, outputs and behaviour against defined thresholds.
- Treat chat templates, tokenizer configurations, adapters and quantisation artefacts as security-relevant code.
- Probe for hidden triggers after every alignment cycle. Safety alignment does not reliably remove backdoors.

**Verify:** insert a labelled canary record into a staging dataset, then prove that you can detect it, trace it and roll it back.

### LLM06 Unbounded Consumption

**The risk.** Uncontrolled inference causes outages, unsustainable cost or model theft. The [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM06_UnboundedConsumption.md) highlights cost asymmetry: a short prompt can force a reasoning model to consume a very large token budget.

**What to do:**

- Limit tokens per minute, tokens per day and estimated cost per request, not only requests per second.
- Set hard spending caps per key, user, team and account. A cap must stop inference. An alert is not a cap.
- Enforce step, recursion, time and cost limits on every agent run, and detect repeated states.
- Restrict the network access of the inference environment.
- Patch serving frameworks, disable unsafe deserialisation and require authentication on all inference endpoints.
- Degrade gracefully under load.

**Verify:** run a looping agent and a maximum-length request in staging. Both must stop at the configured limit.

### LLM07 Misinformation

**The risk.** Incorrect output is trusted and acted on. The preface reports the widest harmful gap here: practitioners ranked this risk near the bottom and the incident record placed it near the top.

**What to do**, from the [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM07_Misinformation.md):

- Ground claims in current, authoritative sources.
- Use a claim-check-act pattern: generate, verify and only then execute.
- Check groundedness and consistency. Do not rely on the model's stated confidence.
- Validate the arguments, authorisation, preconditions and current state of each tool call.
- Require structured output with mandatory fields so that omissions become visible.
- Require approval for high-impact actions.
- Show users which statements are verified and which are assumptions.

**Verify:** maintain a test set that includes unanswerable questions, stale sources and contradictory sources. Measure unsupported claims and omitted facts on every release.

### LLM08 Hidden Context Exposure

**The risk.** An attacker extracts or reconstructs the system prompt, retrieved policy text, tool schemas or workflow rules. The [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM08_HiddenContextExposure.md) tells designers to assume that hidden context is discoverable.

**What to do:**

- Keep credentials, connection strings and tokens out of the context.
- Enforce authorisation, privilege separation and content rules outside the model.
- Separate tasks that need different access levels.

**Verify:** publish the full system prompt to your internal red team. If publication creates a serious finding, the design depends on secrecy and must change.

### LLM09 Vector and Embedding Weaknesses

**The risk.** Similarity search leaks, misleads or fails. The [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM09_VectorAndEmbeddingWeaknesses.md) covers cross-tenant leakage, embedding inversion, retrieval poisoning, retrieval jamming, membership inference and semantic cache poisoning.

**What to do:**

- Enforce tenant scope inside the index query and validate it on the server. Use separate indexes for high-sensitivity tenants.
- Treat embeddings and vector backups at the same sensitivity as the source documents, because embeddings can be inverted to recover text.
- Do not mix external, partner and confidential content in one index without hard isolation.
- Normalise content before embedding and record its source, ingestion time, trust tier and pipeline version.
- Do not return raw similarity scores to clients.
- Delete embeddings when the source is deleted, and reconcile regularly.
- Re-embed the whole corpus when you change the embedding model.

**Verify:** delete a source document and confirm that its vectors, cache entries and backups follow the documented retention rule.

### LLM10 Improper Output Handling

**The risk.** Model output reaches a browser, shell, database or file system without validation. The [entry](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM10_ImproperOutputHandling.md) lists cross-site scripting, request forgery, privilege escalation and remote code execution as consequences.

**What to do:**

- Treat model output as untrusted user input.
- Encode output for its destination: HTML, JavaScript, SQL, shell or terminal.
- Use parameterised queries for every database operation that involves model output.
- Apply a strict Content Security Policy.
- Disable automatic loading of Markdown images, link previews and iframes, or restrict them to an allowlist. An image URL can carry stolen data out of the conversation.
- Remove control characters such as ANSI escape sequences before writing to terminals or logs.

**Verify:** make the model return a script tag, a remote image URL, a SQL fragment and an ANSI sequence. Confirm that each one is inert.

---

## OWASP Top 10 for Agentic Applications 2026

The LLM list covers the model as a component. When the model gains tools, memory and autonomy, OWASP directs you to pair it with the [Top 10 for Agentic Applications](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf), published in December 2025 as version 2026.

| ID    | Risk                                 | Controls to implement                                                                                             |
| ----- | ------------------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| ASI01 | Agent Goal Hijack                    | Treat all natural-language input as untrusted, lock goals under change control, pause on goal drift               |
| ASI02 | Tool Misuse and Exploitation         | Per-tool least privilege, dry-run previews, egress allowlists, a policy check before execution                    |
| ASI03 | Identity and Privilege Abuse         | One identity per agent, short-lived task-scoped tokens, authorisation for each privileged step                    |
| ASI04 | Agentic Supply Chain Vulnerabilities | Signed manifests, pinned tools and prompts, curated registries, a supply chain kill switch                        |
| ASI05 | Unexpected Code Execution (RCE)      | No `eval` in production agents, sandboxed non-root execution, static scan before running generated code           |
| ASI06 | Memory and Context Poisoning         | Scan memory writes, isolate sessions and tenants, expire unverified memory, support rollback                      |
| ASI07 | Insecure Inter-Agent Communication   | Mutual authentication, signed messages, anti-replay protection, pinned protocol versions, typed schemas           |
| ASI08 | Cascading Failures                   | Trust boundaries, quotas, circuit breakers between planner and executor, tamper-evident logs                      |
| ASI09 | Human-Agent Trust Exploitation       | Multi-step approval, plain-language risk summaries, separation of preview from effect                             |
| ASI10 | Rogue Agents                         | Trust zones, behavioural monitoring, kill switches, credential revocation, fresh attestation before reintegration |

This document predates the 2026 LLM list and refers to 2025 IDs. Read its `LLM06:2025` as `LLM03:2026` and its `LLM05:2025` as `LLM10:2026`.

### Enforce Policy Outside the Model

The most important agent control is a deterministic gate between the model's proposal and the real action. The example below is a teaching example that uses only the Python standard library. It denies unknown tools, enforces a call budget, checks the user's own scope, validates arguments, binds approval to the exact arguments and applies the Rule of Two.

```python
import hashlib
import json
from collections.abc import Callable
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Tool:
    scope: str
    valid: Callable[[dict], bool]
    sensitive: bool = False      # B: returns sensitive data
    effect: bool = False         # C: changes state or communicates externally
    untrusted: bool = False      # A: returns untrusted content
    irreversible: bool = False


@dataclass
class Session:
    user_scopes: frozenset[str]
    max_calls: int = 20
    calls: int = 0
    saw_untrusted: bool = False
    saw_sensitive: bool = False
    approvals: set[str] = field(default_factory=set)


def fingerprint(name: str, args: dict) -> str:
    payload = json.dumps([name, args], sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()


def authorize(tools: dict[str, Tool], s: Session, name: str, args: dict) -> str:
    tool = tools.get(name)
    if tool is None or s.calls >= s.max_calls:
        return "deny"
    if tool.scope not in s.user_scopes or not tool.valid(args):
        return "deny"

    all_three = (
        (s.saw_untrusted or tool.untrusted)
        and (s.saw_sensitive or tool.sensitive)
        and tool.effect
    )
    key = fingerprint(name, args)
    if (all_three or tool.irreversible) and key not in s.approvals:
        return "needs_approval"

    s.approvals.discard(key)     # an approval is valid for one use
    s.calls += 1
    s.saw_untrusted |= tool.untrusted
    s.saw_sensitive |= tool.sensitive
    return "allow"
```

Only trusted application code may add to `approvals`, after a person has seen the exact arguments. Set `saw_untrusted` to `True` at the start when the user or the opening context is untrusted. A production version also needs durable state, concurrency control, audit logging and downstream authorisation.

### Remove Invisible Instructions

OWASP lists the Unicode ranges to strip at every ingest and render boundary.

```python
import re

INVISIBLE = re.compile(
    "[\U000E0000-\U000E007F\uFE00-\uFE0F\u200B\u200C\u200D\u2060]"
)


def strip_invisible(text: str) -> str:
    return INVISIBLE.sub("", text)
```

**Side effect:** these ranges include characters with legitimate uses. Zero-width joiners build combined emoji, and zero-width joiners and non-joiners control letter shaping in scripts such as Persian and Hindi. Test with the languages your users write. This filter does not stop instructions written in visible text.

---

## NIST AI Risk Management Framework

[AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) was published in January 2023. It is voluntary. Its [Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) contains 4 functions, 19 categories and 72 subcategories. NIST states that the actions are neither a checklist nor necessarily an ordered set of steps.

Version 1.0 defines seven characteristics of trustworthy AI: valid and reliable, safe, secure and resilient, accountable and transparent, explainable and interpretable, privacy-enhanced and fair with harmful bias managed.

### GOVERN

| Category | Outcome                                                      | Work to complete                                                | Evidence                                   |
| -------- | ------------------------------------------------------------ | --------------------------------------------------------------- | ------------------------------------------ |
| GOVERN 1 | Policies, processes and practices are in place and effective | Legal register, risk tolerance, inventory, retirement procedure | Approved policies, inventory export        |
| GOVERN 2 | Accountability structures exist and people are trained       | Responsibility matrix, training, executive accountability       | Signed charter, training records           |
| GOVERN 3 | Diverse perspectives inform risk decisions                   | Cross-functional review, defined human oversight roles          | Review minutes, oversight role description |
| GOVERN 4 | Teams consider and communicate AI risk                       | Impact documentation, testing practice, incident sharing        | Assessments, incident reviews              |
| GOVERN 5 | Relevant AI actors are engaged                               | Feedback channel for users and affected groups                  | Feedback log and decisions                 |
| GOVERN 6 | Third-party and supply chain risks are addressed             | Supplier standard, contingency plan for supplier failure        | Due diligence files, tested fallback       |

### MAP

| Category | Outcome                                                    | Work to complete                                           | Evidence               |
| -------- | ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------- |
| MAP 1    | Context is established                                     | Purpose, users, laws, assumptions, risk tolerance          | System context record  |
| MAP 2    | The system is categorised                                  | Task, method, knowledge limits, human use of output        | System card            |
| MAP 3    | Capabilities, benefits and costs are understood            | Business case, cost of errors, scope, operator proficiency | Approved business case |
| MAP 4    | Risks are mapped for all components, including third-party | Threat model, bill of materials, licence review            | Threat model, ML-BOM   |
| MAP 5    | Impacts on people and society are characterised            | Likelihood and magnitude of each impact                    | AI impact assessment   |

NIST expects the output of MAP to inform an initial go or no-go decision. Record that decision.

### MEASURE

| Category  | Outcome                                               | Work to complete                                                                                    | Evidence                          |
| --------- | ----------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------- |
| MEASURE 1 | Methods and metrics are selected                      | Metric per significant risk, documented gaps, independent assessors                                 | Test plan                         |
| MEASURE 2 | Systems are evaluated for trustworthy characteristics | Validity, safety, security, transparency, explainability, privacy, fairness and environmental tests | Evaluation and red-team reports   |
| MEASURE 3 | Risks are tracked over time                           | Drift monitoring, emerging-risk review, appeals channel                                             | Dashboards, risk register history |
| MEASURE 4 | Measurement itself is assessed                        | Comparison of test results with production outcomes                                                 | Metric review record              |

### MANAGE

| Category | Outcome                                   | Work to complete                                                | Evidence                          |
| -------- | ----------------------------------------- | --------------------------------------------------------------- | --------------------------------- |
| MANAGE 1 | Risks are prioritised and treated         | Mitigate, transfer, avoid or accept, then record residual risk  | Risk treatment plan, sign-off     |
| MANAGE 2 | Benefits are maximised and harm minimised | Consider non-AI alternatives, define the off switch             | Kill-switch test record           |
| MANAGE 3 | Third-party risks are managed             | Monitor suppliers and pre-trained models for change             | Supplier review, regression tests |
| MANAGE 4 | Treatments are documented and monitored   | Monitoring, appeals, incident response, recovery, communication | Incident records, improvement log |

### Add the Generative AI Profile

[NIST AI 600-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), published in July 2024, identifies 12 risks that generative AI creates or worsens. Assess each one for every generative system and record "not applicable" with a reason where it does not apply.

1. CBRN Information or Capabilities
2. Confabulation
3. Dangerous, Violent, or Hateful Content
4. Data Privacy
5. Environmental Impacts
6. Harmful Bias or Homogenization
7. Human-AI Configuration
8. Information Integrity
9. Information Security
10. Intellectual Property
11. Obscene, Degrading, and/or Abusive Content
12. Value Chain and Component Integration

[OWASP Appendix A](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/Appendix_A_Related_Framework_Mappings.md) gives none of its ten LLM risks a primary mapping to six of these: CBRN capability, violent content, environmental impact, bias, intellectual property and abusive content. A programme based only on the OWASP LLM list therefore leaves governance gaps.

### Prepare for SI RMF 2.0

The [initial public draft, NIST SP 2400-101](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf), is open for comment until 8 February 2027. NIST intends the updated functions, categories and subcategories to be backwards compatible with existing mappings and profiles. I compared the text of both versions:

| Topic                       | AI RMF 1.0                                               | SI RMF 2.0 draft                                                 |
| --------------------------- | -------------------------------------------------------- | ---------------------------------------------------------------- |
| Functions and subcategories | 4 functions, 72 subcategories                            | 4 functions, 72 subcategories                                    |
| Trustworthy characteristics | 7                                                        | 8, adding "Accurate, with Systematic Error Managed"              |
| Fairness                    | "Fair – with harmful bias managed"                       | "Fair", with bias treated as systematic error under accuracy     |
| GOVERN 3                    | Workforce diversity, equity, inclusion and accessibility | Cross-functional expertise, accessibility and broad input        |
| GOVERN 4.1                  | "Critical thinking and safety-first mindset"             | "Critical thinking and a risk-aware mindset"                     |
| MANAGE 2.1                  | Considers viable non-AI alternatives                     | Prioritises risk management resources by magnitude or likelihood |
| MEASURE 2.12                | Environmental impact and sustainability                  | Resource use and efficiency                                      |

_Recommendation:_ keep AI RMF 1.0 as your control baseline until NIST publishes a final version. Keep testing for harmful bias, because anti-discrimination law and the EU AI Act apply regardless of NIST's wording.

### Track the Related NIST Work

| Publication                                                                                                | Status on 28 December 2026                              | Use                                                       |
| ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | --------------------------------------------------------- |
| [NIST AI 100-2 E2025](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)                                     | Final, March 2025                                       | Shared vocabulary for adversarial attacks                 |
| [SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final)                                               | Final, July 2024                                        | Secure development practices for generative AI            |
| [IR 8596, Cyber AI Profile](https://csrc.nist.gov/pubs/ir/8596/iprd)                                       | Preliminary draft, 16 December 2025                     | Mapping AI security to Cybersecurity Framework 2.0        |
| [IR 8605](https://csrc.nist.gov/pubs/ir/8605/ipd) and [IR 8605A](https://csrc.nist.gov/pubs/ir/8605/a/ipd) | Drafts, 11 December 2026, comments due 12 February 2027 | SP 800-53 control overlays: method and predictive systems |

NIST [plans to release](https://csrc.nist.gov/projects/cosais) the overlay volumes for generative and agentic systems in 2027.

---

## ISO/IEC 42001 AI Management System

[ISO/IEC 42001:2023](https://www.iso.org/standard/42001) specifies requirements for establishing, implementing, maintaining and continually improving an AI management system. It applies to organisations that develop, provide or use AI systems. ISO [does not certify organisations](https://www.iso.org/insights/iso-42001-explained). Independent certification bodies do, and certification is voluntary.

The certificate covers the management system within a defined scope. It does not certify that a model is safe, accurate or lawful.

### Complete the Mandatory Clauses

Clauses 4 to 10 contain the requirements.

| Clause         | What it covers                                                                       | Work to complete                                                                        |
| -------------- | ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| 4 Context      | Internal and external issues, interested parties, scope                              | Define your AI role, list interested parties and write the scope statement              |
| 5 Leadership   | Commitment, AI policy, roles                                                         | Obtain a signed AI policy and named authorities                                         |
| 6 Planning     | 6.1.2 risk assessment, 6.1.3 risk treatment, 6.1.4 impact assessment, 6.2 objectives | Write the methods, produce the Statement of Applicability and set measurable objectives |
| 7 Support      | Resources, competence, awareness, communication, documented information              | Fund the programme, train people and control documents                                  |
| 8 Operation    | 8.2 risk assessment, 8.3 risk treatment, 8.4 impact assessment                       | Run the methods from clause 6 on real systems and keep the results                      |
| 9 Performance  | Monitoring, internal audit, management review                                        | Measure objectives, audit the system and hold the review                                |
| 10 Improvement | Continual improvement, nonconformity and corrective action                           | Record each nonconformity, its cause, its correction and proof that it worked           |

**Risk assessment and impact assessment are separate tasks.** Clause 6.1.2 addresses AI risk, and clause 6.1.4 addresses the consequences of AI systems for individuals, groups and society. One document that considers only business risk does not satisfy both. [ISO/IEC 42005:2025](https://www.iso.org/standard/42005) gives guidance on impact assessment, and [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html) gives guidance on AI risk management.

### Assess All 38 Annex A Controls

Annex A is a reference list, not a list of controls that every organisation must adopt. [ISO explains](https://www.iso.org/insights/iso-42001-explained) that organisations may not need every control and may add their own. The Statement of Applicability records which controls apply and justifies each inclusion and exclusion.

| Control | Title                                                               | Example evidence                          |
| ------- | ------------------------------------------------------------------- | ----------------------------------------- |
| A.2.2   | AI policy                                                           | Approved policy                           |
| A.2.3   | Alignment with other organizational policies                        | Policy cross-reference                    |
| A.2.4   | Review of the AI policy                                             | Dated review minutes                      |
| A.3.2   | AI roles and responsibilities                                       | Responsibility matrix                     |
| A.3.3   | Reporting of concerns                                               | Reporting channel and case log            |
| A.4.2   | Resource documentation                                              | AI inventory                              |
| A.4.3   | Data resources                                                      | Dataset register                          |
| A.4.4   | Tooling resources                                                   | Tool register                             |
| A.4.5   | System and computing resources                                      | Infrastructure record                     |
| A.4.6   | Human resources                                                     | Skills matrix                             |
| A.5.2   | AI system impact assessment process                                 | Procedure and triggers                    |
| A.5.3   | Documentation of AI system impact assessments                       | Completed assessments                     |
| A.5.4   | Assessing AI system impact on individuals and groups of individuals | Affected-group analysis                   |
| A.5.5   | Assessing societal impacts of AI systems                            | Societal impact section                   |
| A.6.1.2 | Objectives for responsible development of AI system                 | Development objectives                    |
| A.6.1.3 | Processes for responsible design and development of AI systems      | Secure AI development standard            |
| A.6.2.2 | AI system requirements and specification                            | Requirements record                       |
| A.6.2.3 | Documentation of AI system design and development                   | Design and architecture records           |
| A.6.2.4 | AI system verification and validation                               | Evaluation and red-team reports           |
| A.6.2.5 | AI system deployment                                                | Release checklist and approval            |
| A.6.2.6 | AI system operation and monitoring                                  | Monitoring plan and alerts                |
| A.6.2.7 | AI system technical documentation                                   | System card and technical file            |
| A.6.2.8 | AI system recording of event logs                                   | Log specification and samples             |
| A.7.2   | Data for development and enhancement of AI system                   | Data management process                   |
| A.7.3   | Acquisition of data                                                 | Source, licence and consent records       |
| A.7.4   | Quality of data for AI systems                                      | Data quality report                       |
| A.7.5   | Data provenance                                                     | Lineage record                            |
| A.7.6   | Data preparation                                                    | Preparation method and rationale          |
| A.8.2   | System documentation and information for users                      | User instructions and stated limitations  |
| A.8.3   | External reporting                                                  | Public channel for adverse impact reports |
| A.8.4   | Communication of incidents                                          | Notification plan                         |
| A.8.5   | Information for interested parties                                  | Register of reporting obligations         |
| A.9.2   | Processes for responsible use of AI systems                         | Acceptable-use process                    |
| A.9.3   | Objectives for responsible use of AI system                         | Use objectives and oversight design       |
| A.9.4   | Intended use of the AI system                                       | Usage monitoring against stated purpose   |
| A.10.2  | Allocating responsibilities                                         | Shared-responsibility matrix              |
| A.10.3  | Suppliers                                                           | Supplier assessments and contracts        |
| A.10.4  | Customers                                                           | Customer commitments and guidance         |

The standard is a paid document. The titles above come from the [AI RMF to ISO/IEC 42001 crosswalk hosted by NIST](https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf), which references the final draft and lists the matching Annex B numbers. NIST states that hosting a crosswalk [does not imply endorsement](https://airc.nist.gov/airmf-resources/crosswalks/). Check the wording against a purchased copy before an audit.

### Get Certified

1. Define a scope that you can defend. Start with a small set of systems.
2. Perform a gap analysis against clauses 4 to 10 and Annex A.
3. Operate the system long enough to generate real evidence.
4. Complete an internal audit and a management review.
5. Select a certification body. [ISO/IEC 42006:2025](https://www.iso.org/standard/42006) sets the requirements for bodies that audit and certify AI management systems. Ask for proof of accreditation that covers ISO/IEC 42001.
6. Pass the stage 1 audit, which reviews documentation and readiness.
7. Pass the stage 2 audit, which tests implementation and effectiveness.
8. Complete surveillance audits, then recertify at the end of the three-year cycle.

The stage descriptions and the three-year cycle come from search extracts of third-party guides, [including this one](https://www.permit.io/blog/iso-42001-certification-guide), not from the text of ISO/IEC 17021-1, which I have not read. Confirm the audit schedule with your certification body.

If you already hold ISO/IEC 27001, reuse its document control, internal audit, management review and corrective action processes. ISO/IEC 42001 follows the same harmonised structure. ISO/IEC 27001 does not replace the AI impact assessment.

---

## EU AI Act After the Omnibus

The Act is [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), amended by [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng). The Commission's [Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act) publishes the amended timeline.

| Date            | What applies                                                                                                                    | Status  |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------- |
| 2 February 2025 | AI literacy and the original prohibited practices                                                                               | Active  |
| 2 August 2025   | Obligations for general-purpose AI model providers, governance rules                                                            | Active  |
| 2 August 2026   | Article 50 transparency duties, enforcement at national and EU level                                                            | Active  |
| 2 December 2026 | Ban on AI systems for non-consensual intimate content and child sexual abuse material                                           | Active  |
| 2 December 2026 | End of the Article 50(2) transition for generative systems placed on the market before 2 August 2026                            | Active  |
| 2 August 2027   | At least one regulatory sandbox per Member State. Deadline for general-purpose models placed on the market before 2 August 2025 | Pending |
| 2 December 2027 | High-risk obligations for Annex III systems                                                                                     | Pending |
| 2 August 2028   | High-risk obligations for AI in products covered by Annex I                                                                     | Pending |
| 2 August 2030   | Deadline for providers and deployers of high-risk systems intended for use by public authorities                                | Pending |

[Article 111](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-111) limits the duties for other high-risk systems already on the market before their application date: the Act applies to them only if their design changes significantly from that date.

### Meet the Duties That Apply Now

- **Screen for prohibited practices.** The Commission lists [nine](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai), including social scoring, untargeted scraping of facial images and emotion recognition in workplaces and education, subject to the exceptions in Article 5.
- **Check image, video and audio generators.** The new ban also reaches systems that make prohibited content a reasonably foreseeable and reproducible outcome and lack reasonable and adequate safeguards.
- **Support AI literacy** under Article 4.
- **Tell people they are interacting with an AI system** unless that is obvious.
- **Mark synthetic audio, image, video and text** in a machine-readable format if you provide the generating system.
- **Disclose deep fakes** and AI-generated text published to inform the public on matters of public interest. Exceptions apply, including for text under human review with editorial responsibility.
- **Meet the model provider duties** in [Article 53](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-53) if you place a general-purpose model on the market: technical documentation, information for downstream providers, a copyright policy and a public training-content summary. Models with systemic risk carry the additional duties in [Article 55](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-55).

### Prepare for High-Risk Duties

| Provider duty                                              | Article |
| ---------------------------------------------------------- | ------- |
| Risk management system across the lifecycle                | 9       |
| Data governance and bias examination                       | 10      |
| Automatic event logging                                    | 12      |
| Instructions and transparency for deployers                | 13      |
| Effective human oversight, including the ability to stop   | 14      |
| Accuracy, robustness and cybersecurity                     | 15      |
| Quality management system                                  | 17      |
| Conformity assessment, EU declaration and CE marking       | 16      |
| Registration in the EU database for most Annex III systems | 49      |
| Post-market monitoring                                     | 72      |
| Serious incident reporting                                 | 73      |

[Deployers](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26) of high-risk systems must follow the instructions for use, assign competent human oversight, control the relevance of input data they supply, monitor operation, keep logs for at least six months, inform workers before workplace use and inform people who are subject to Annex III decisions. Public bodies, private entities that provide public services and deployers of certain credit-scoring and insurance systems must also complete a [fundamental rights impact assessment](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-27).

**A deployer can become a provider.** Under [Article 25](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-25), putting your name on a high-risk system, modifying it substantially or changing the purpose of another system so that it becomes high-risk transfers the provider obligations to you.

**ISO/IEC 42001 does not give presumption of conformity.** The Commission describes EN 18286:2026 as [the only AI quality management standard that does](https://digital-strategy.ec.europa.eu/en/library/first-harmonised-standard-supporting-ai-act-published-official-journal), for the Article 17 requirements that it covers. It is designed to be layered on top of ISO/IEC 42001.

### Know the Penalties

[Article 99](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-99) sets the maximum administrative fines. The higher of the two figures applies to an undertaking.

| Infringement                                                   | Maximum amount  | Maximum share of worldwide annual turnover |
| -------------------------------------------------------------- | --------------- | ------------------------------------------ |
| Prohibited practices                                           | EUR 35 million  | 7%                                         |
| Listed operator obligations, including Articles 16, 26 and 50  | EUR 15 million  | 3%                                         |
| Incorrect, incomplete or misleading information to authorities | EUR 7.5 million | 1%                                         |

For SMEs, the lower figure applies in all three rows. For small mid-cap companies, the lower figure applies in the second and third rows.

---

## Colorado SB26-189

Colorado repealed and reenacted its 2024 AI law. [SB26-189](https://leg.colorado.gov/bills/sb26-189) became law on 14 May 2026, and its developer duties start on **1 January 2027**. It covers automated decision-making technology that materially influences decisions about education, employment, housing, financial services, insurance, health care or essential government services.

According to the official summary of the enacted law:

- Developers give deployers documentation of intended uses, training data categories, known limitations and instructions for human review.
- Deployers give consumers clear notice at the point of interaction.
- Deployers describe the technology's role in plain language within 30 days after an adverse outcome.
- Consumers can request their personal data, correct factual errors and request meaningful human review.
- Developers and deployers keep compliance records for at least three years.
- The attorney general enforces the law. The law creates no new private right of action.

This guide does not survey other US states or other countries. Add the laws of every jurisdiction where you operate to your legal register, together with privacy, employment, consumer, copyright and sector rules.

---

## One Control Set, Many Frameworks

The RMF column for the OWASP risks follows [OWASP Appendix A](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/Appendix_A_Related_Framework_Mappings.md) where it provides a mapping. The remaining alignments are my own. They show where one piece of evidence is reusable. They do not prove compliance.

| Control                       | OWASP                      | NIST AI RMF 1.0            | ISO/IEC 42001              | EU AI Act  |
| ----------------------------- | -------------------------- | -------------------------- | -------------------------- | ---------- |
| AI inventory                  | All                        | GOVERN 1.6                 | A.4.2 to A.4.6             | 49         |
| Risk classification           | All                        | MAP 1, MAP 2               | 6.1.2, 8.2                 | 5, 6       |
| Impact assessment             | LLM02, LLM09               | MAP 5                      | 6.1.4, 8.4, A.5.2 to A.5.5 | 27         |
| Tool authorisation            | LLM01, LLM03, ASI02, ASI03 | MANAGE 4                   | A.6.1.3, A.9.2             | 14, 15     |
| Supplier and model provenance | LLM04, ASI04               | GOVERN 6, MAP 4, MANAGE 3  | A.7.5, A.10.3              | 25         |
| Data governance               | LLM02, LLM05, LLM09        | MEASURE 2.10, MEASURE 2.11 | A.7.2 to A.7.6             | 10         |
| Evaluation and red teaming    | All                        | MEASURE 1, MEASURE 2       | A.6.2.4                    | 9, 15      |
| Human oversight               | LLM03, LLM07, ASI09        | GOVERN 3.2, MAP 3.5        | A.9.2, A.9.3               | 14, 26     |
| Logging and monitoring        | All                        | MEASURE 2.4, MEASURE 3     | A.6.2.6, A.6.2.8           | 12, 26, 72 |
| Incident response             | LLM02, ASI10               | GOVERN 4.3, MANAGE 4       | A.8.4, 10.2                | 73         |
| User transparency             | LLM07, ASI09               | MEASURE 2.8                | A.8.2, A.8.5               | 13, 50     |

For verifiable technical requirements, use the [OWASP AISVS 1.0](https://github.com/OWASP/AISVS/tree/main/1.0/en). Its 12 chapters contain "Verify that" statements at levels L1 to L3, and the 2026 LLM list includes a [mapping to those chapters](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLMZZ_Appendix_AISVS_Mapping.md).

---

## Assess Third-Party AI

A purchased system stays in your inventory and your risk register. _Recommendation:_ obtain written answers to these questions before signing.

1. Which models, subprocessors and hosting regions are used?
2. Is our data used for training? How is the answer enforced technically?
3. How long are prompts, outputs, embeddings and logs retained?
4. How are tenants isolated in indexes, caches and memory?
5. Which adversarial tests were performed, by whom, against which version?
6. How much notice do we receive before the model or its behaviour changes?
7. Can we pin a version and roll back?
8. How quickly will you notify us of an incident?
9. What does any ISO/IEC 42001 certificate cover? Request the scope statement and the Statement of Applicability.
10. Which EU AI Act role do you accept, and which documentation do you provide?
11. How do we export our data and leave?

Put the answers that matter into the contract. A questionnaire response is not an enforceable commitment.

---

## Test, Monitor and Respond

### Gate Every Release

_Recommendation:_ block the release when any of these checks fails.

- [ ] The inventory record, risk tier and impact assessment are current.
- [ ] The threat model covers every tool, data source and trust boundary.
- [ ] Models, prompts, tools and datasets are pinned and verified.
- [ ] Access tests pass for each role and tenant.
- [ ] The evaluation set meets thresholds that were set before the test ran.
- [ ] The red team tested the deployed configuration, including indirect injection.
- [ ] Output handling tests pass for every destination.
- [ ] Token, cost, time and step limits stop a runaway request.
- [ ] The kill switch and rollback were exercised, not only documented.
- [ ] User notices and content marking are live.
- [ ] A named person accepted the residual risk in writing.

Repeat the affected tests after a change to the model, prompt, tool, retrieval corpus, permission or intended use. A model upgrade is a new system for testing purposes.

### Monitor in Production

| Signal                                       | Reveals                                |
| -------------------------------------------- | -------------------------------------- |
| Denied tool calls per agent and user         | Injection, misconfiguration or probing |
| Tool sequences that differ from the baseline | Goal hijack or a rogue agent           |
| Cross-tenant retrieval attempts              | Broken isolation                       |
| Unsupported-claim rate on sampled output     | Misinformation                         |
| Human override and approval rates            | Poor quality or approval fatigue       |
| Tokens and cost per task                     | Loops and resource abuse               |
| Outcome differences between groups           | Unfair treatment                       |
| Complaints and appeals                       | Harm that technical metrics miss       |

An approval rate near 100% with very short review times is evidence that oversight is not working.

### Run the Incident Playbook

1. **Detect and classify.** Include harmful output, unfair decisions and unauthorised agent actions, not only data breaches.
2. **Contain.** Disable the tool or agent, revoke its credentials, freeze memory writes and roll back.
3. **Preserve.** Keep prompts, retrieved content, tool calls, approvals, model version and configuration under restricted access.
4. **Assess.** Identify affected people, data classes, decisions and jurisdictions.
5. **Notify.** Start each legal clock separately.
6. **Eradicate.** Remove poisoned memory, cache entries, vectors and artefacts. Deleting only the source document leaves copies.
7. **Recover.** Repeat the release gate before you restore autonomy.
8. **Learn.** Add the attack to the regression suite and update the risk register.

For high-risk systems, once the duty applies, [Article 73](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-73) requires providers to report a serious incident no later than 15 days after becoming aware of it. The limit is 10 days for a death. It is 2 days for a widespread infringement or an incident defined in Article 3(49)(b). Data protection law can impose shorter limits for the same event.

---

## Implementation Roadmap

_Recommendation:_ use this sequence for a mid-sized organisation. Adjust the durations to your number of systems.

| Phase                    | Work                                                                                                       | Exit evidence                                        |
| ------------------------ | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| Phase 1, days 1 to 30    | Appoint owners, build the inventory, screen for prohibited uses, remove secrets from prompts, cap spending | Inventory, charter, prohibited-use screening record  |
| Phase 2, days 31 to 90   | Publish policies, classify systems, threat-model the riskiest systems, add tool gates, start training      | Policy set, risk register, first impact assessments  |
| Phase 3, days 91 to 180  | Red-team, automate evaluations, reassess suppliers, exercise the incident playbook                         | Test reports, release gate, exercise report          |
| Phase 4, days 181 to 365 | Complete the Statement of Applicability, internal audit and management review, then book stage 1           | Audit report, corrective actions, certification plan |
| Continuous               | Monitor, retest after change, review laws and frameworks each quarter                                      | Dashboards, review minutes                           |

**If you can do only five things this week:**

1. List every AI system that can take an action.
2. Remove credentials from prompts and tool descriptions.
3. Put a deterministic authorisation check in front of every state-changing tool.
4. Set a hard spending cap on every model key.
5. Name the person who can switch each system off, then test the switch.

---

## Mistakes to Avoid

- **Using the 2025 OWASP IDs without a year.** The same number now names a different risk.
- **Planning for 2 August 2026 as the high-risk date.** The Omnibus replaced it.
- **Pausing EU work because of the delay.** Prohibitions, AI literacy, general-purpose model duties and transparency duties already apply.
- **Treating an ISO/IEC 42001 certificate as AI Act compliance.** It does not give presumption of conformity.
- **Treating the NIST draft as final.** SI RMF 2.0 is open for comment.
- **Using a second model as the only security boundary.** A model-based filter is susceptible to the same class of attack.
- **Writing "human in the loop" without details.** Name the person, the information they see, the time they have and their authority to refuse.

---

## How This Guide Was Verified

| Source                               | Verification performed                                                                                                                                 |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| OWASP LLM Top 10 2026                | Read the preface and the description, risks and mitigations of all ten entries in the official repository                                              |
| OWASP Agentic Top 10 2026            | Read the titles and mitigations in the official PDF                                                                                                    |
| NIST AI RMF 1.0 and SI RMF 2.0 draft | Read and compared the Core tables. Counted 72 subcategories in each                                                                                    |
| EU AI Act                            | Read the amended articles on the Commission's Service Desk. EUR-Lex did not serve its pages to my tools                                                |
| Colorado SB26-189                    | Read the official summary of the enacted law, not the full statute                                                                                     |
| ISO standards                        | **Not read in full.** ISO texts are paid and iso.org blocked direct access. Facts come from search extracts of ISO pages and the NIST-hosted crosswalk |

The two Python examples were executed with tests before publication. Recheck the linked sources before a legal, audit or procurement decision, because several NIST drafts and EU implementation measures are still in progress.

---

## Primary Sources

- [OWASP Top 10 for LLM Applications 2026, canonical source](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final)
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [OWASP AISVS](https://github.com/OWASP/AISVS)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
- [NIST SP 2400-101, SI RMF 2.0 initial public draft](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf)
- [ISO/IEC 42001:2023](https://www.iso.org/standard/42001)
- [European Commission, AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [AI Act Service Desk, article explorer](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113)
- [Colorado SB26-189](https://leg.colorado.gov/bills/sb26-189)

The OWASP documents are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The risk names and summarised mitigations are adapted from them.
