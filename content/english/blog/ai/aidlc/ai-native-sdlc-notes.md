+++
date = '2026-12-25T10:20:00+10:00'
draft = false
title = 'The AI-Native SDLC Playbook: A Stage-by-Stage Breakdown'
tags = ['AI-Native SDLC', 'AI SDLC', 'Agentic AI', 'Claude Code', 'Software Engineering', 'DevOps']
summary = "A structured guide to Anthropic's AI-native SDLC playbook: the artifact chain, six stages, controls, metrics and adoption order."
+++

[Anthropic AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) Written by Louis Claxton, a Forward Deployed Engineer at Anthropic, the playbook describes how to redesign the software development lifecycle around coding agents while keeping human accountability.

For a comparison with AWS AI-DLC and other approaches, see [AI-Driven SDLC and AI-DLC: The Major Approaches Compared, and How to Choose]({{< relref "blog/ai/aidlc/ai-driven-sdlc.md" >}}).
# AI-Native SDLC: Study Notes

Source: [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) (Anthropic, Louis Claxton, 21 Aug 2026). These are condensed notes in fresh wording. Diagrams in Mermaid are my own.

## 1. The core idea

AI made **writing code** fast. Everything around the code still runs at human speed, so that is where work now piles up.

- The bottleneck moves to **planning, review/testing and deployment**.
- Controls built for human authors (reading every line) stop scaling.
- Governance gets expensive when exceptions wait for weekly or monthly committees.
- Example: security teams sized for human output either build a backlog or let code ship under-reviewed.

**Fix:** redesign the whole lifecycle, keeping the control *goals* but changing how they are *enforced*. Humans stay accountable for judgment calls.

![Build shrinks while human-speed stages don't](https://assets.claude.com/90fb4ed05417570c9d4ff95d33bef9502c765da4.png)

## 2. The mental model

A **loop**, not a line. Each stage commits an **artifact** to version control, and that commit starts the next stage.

```mermaid
flowchart LR
  P[Plan<br/>intent.md] --> D[Design<br/>spec.md]
  D --> B[Build<br/>plan.md, code, tests]
  B --> T[Test<br/>checks, evals]
  T --> Dp[Deploy<br/>PR, findings, gates]
  Dp --> M[Maintain<br/>incident record]
  M -->|new intent.md| P
```

![The AI-native loop (original figure)](https://assets.claude.com/75c8e050ace91c2b288498fe45384469cfb00aa2.png)

- The commit chain **is the audit trail**: who asked, what the agent did, who approved.
- Start by prompting each step by hand. Automate the triggers later.
- People review what the agent flags instead of starting from scratch.

### Old vs new

| Stage | Before | After |
|---|---|---|
| Plan | Workshops and sign-offs | Originator + Claude write `intent.md` |
| Design | Separate analyst and designer phases | One session produces `spec.md`, guided by skills |
| Build | Hand-written code, docs afterwards | Plan first, AI writes code and tests, knowledge lives in files |
| Test | QA gates between stages | Continuous self-checks and evals |
| Deploy | Humans read every line | Agent review layers, hooks as gates, humans judge risk |
| Maintain | Humans watch for bugs | Agents detect, diagnose and feed the loop |

## 3. Stage by stage

### Plan: capture intent
- **`intent.md`** = a proto-spec in the originator's own words: problem, desired outcome, affected users/systems, constraints, open questions.
- Sources: a person's idea, a ticket, or a production alert.
- Claude questions the person like an analyst would; the person corrects it; it is committed. Non-git users can do this through a connector.
- The **product owner** accepts or rejects. Needs no prior setup beyond a template and a shared, versioned folder.

### Design: requirements + design together
- Claude turns `intent.md` into **`spec.md`**, applying brand, security, compliance and UX **skills**, and flagging concerns (especially conflicting policies).
- Product owner **reviews** rather than writes, settles flags with policy owners, and consults a tech lead on higher-risk work.
- Automate over time: manual prompt → slash command → job triggered by merging intent.
- UI work: mock in Claude Design, then export to Claude Code.

### Build: five practices

**a) Plan mode first.** Claude reads the code but edits nothing until you accept the plan.
- A good `plan.md` names files, order of work, risks and proof (tests).
- Challenge it: what could break, what is riskiest, what was rejected?
- Quality bar: someone who never saw the chat could implement it.
- If the code departs from the plan, update the plan in the same commit.

**b) Auto mode.** After plan approval, Claude edits without asking each time. Suits small-blast-radius, well-tested work with mature guardrails. Human attention moves from watching edits to reviewing results.

**c) `CLAUDE.md`** = onboarding notes for the agent.
- Commands, conventions, architecture, common mistakes.
- Generate with `/init`, then trim. Keep **under a page**. Commit it.
- Rule of thumb: **same mistake twice → add it.**

**d) Skills** = institutional knowledge that must be applied consistently.
- A folder with `SKILL.md` (when to trigger + what to do), in `.claude/skills/` or shared as a plugin.
- Has a named policy owner. Test that it actually triggers.
- Skills are **advisory**, not enforcement.

**e) Parallel sessions and subagents.**
- *Parallel session:* a separate Claude instance in its own **git worktree**.
- *Subagent:* a scoped helper inside one session, with its own context and tool limits (e.g. verifier, researcher, simplifier), defined in `.claude/agents/`.
- Split work by files touched. Start with 2–3; the limit is your **review capacity**.

### Test: two feedback systems

**a) Self-verification loop (per task)**
- One command each for build and test, failing loudly.
- Give measurable targets ("endpoint returns 200 with new field").
- **Bugs:** write a failing test → confirm it fails correctly → commit → fix *without editing the test*.
- **UI:** build → screenshot → compare with mock → adjust.
- Stop the agent weakening its own checks (hook or review).
- A verifier subagent is different: one final check with fresh context.

**b) Continuous evals (for the agent's setup)**
- Start with **20–50 real tasks** with accepted outcomes.
- Run in CI on a schedule and whenever `CLAUDE.md`, skills or hooks change; also use when swapping models.
- A drop in pass rate is reviewed before merge.
- **Every production incident becomes an eval.** Retire or add cases as models improve.

### Deploy: three practices

**a) AI in PR review**
- Claude reviews PRs and also fixes comments on its own.
- **`REVIEW.md`** defines passes (bugs, security, compliance with spec/plan), what counts as *Important* vs *Nit*, and what to skip.
- **The author agent can never approve.** A human code owner does.
- Repeat findings go into `CLAUDE.md`. Tune monthly and cap nits.

**b) Hooks as approval gates**
- A hook runs before an action and can **allow, ask or block**.
- Build hooks: protect paths, format/lint, keep secrets out. Keep them fast; avoid approval prompts mid-build.
- Release hooks: require named authorisation. A block should explain how to get approval.
- Team hooks: `.claude/settings.json`. Non-negotiable ones: **managed settings** engineers can't override.
- Gotchas:
  - Exit code **2** blocks.
  - Project hooks don't run if Claude starts in a subfolder.
  - A Bash-only gate misses deploys made through MCP.
  - If only managed hooks are allowed, project hooks are blocked.

**Locked-down enterprise settings cover:** denying secret files and network tools, pre-allowing safe commands, disabling permission bypass, OS sandbox with domain allowlist (and refusing to run without it), protecting credentials, approved-only hooks/plugins/MCP servers, and a minimum version. Treat any example as a starting point to tailor.

**c) CI/CD**
- Use `claude -p` for judgment steps. Start **read-only** (triage failures, draft changelogs), then gated writes via PR.
- Sandbox, short-lived scoped tokens, no standing production credentials.
- Deploy/status/rollback exposed as **MCP tools**.
- Autonomy by environment: **dev free, staging in between, production needs a release manager**.
- **Rehearse rollback** before the agent needs it.

### Maintain: close the loop

**a) Control-band monitoring.** A deterministic script (no model) watches a metric against a rolling baseline.

```mermaid
flowchart TD
  X[Metric monitored] --> Y{How far off baseline?}
  Y -->|1 sigma| L[Log only]
  Y -->|2 sigma| G[Claude diagnoses, read-only]
  Y -->|3 sigma| A[Claude proposes: PR or pre-approved runbook]
  G --> I[intent.md]
  A --> R[Normal review gates]
  I --> H[Human triage: fix, schedule, dismiss]
```

- Rules such as Western Electric catch slow drift as well as spikes.
- Dismissals tune the bands. Shipped fixes get an eval.
- Examples: quarantine a flaky test, roll back after an error spike, report slowing PR cycle time.

**b) Scheduled security scans.** Code changes and models improve, so one-off scans go stale.
- Claude Security (public beta, Enterprise, GitHub) scans connected repos and validates findings with a confidence rating. The article says it runs on Mythos 5 and is billed by usage, so set a spend limit.
- Baseline scan → schedule (weekly is a good default) → triage, recording dismissal reasons.
- Small fix → PR. Wide or architectural → `intent.md`.
- It **adds to** static and dependency scanning, not replaces it.

**c) Claude Tag (Slack).** Claude joins channels under its own identity as first responder, investigates with the team, confirms recovery, and saves lessons to a versioned file. Small fixes become PRs; bigger ones become `intent.md`.

![Channel as audit trail](https://assets.claude.com/c84d83832da7d5dcc41d79cd919446480f7755a7.png)

## 4. Key distinctions (learn these)

| Pair | Difference |
|---|---|
| Skill vs Hook | Makes violations rare vs makes them nearly impossible |
| `CLAUDE.md` vs Skill | General repo context vs a specific policy applied consistently |
| Parallel session vs Subagent | More tasks at once vs keeping one task focused |
| Feedback loop vs Verifier | Runs throughout vs fresh final check |
| Tests vs Evals | Check the code vs check the agent's setup |
| Detection vs Diagnosis | Deterministic script vs Claude |

**Source of truth** (when Jira, ServiceNow etc. already exist): pick one per artifact. Either the **repo**, or the **legacy system** (synced via MCP). Minimum: **cross-link** record IDs and commit SHAs.

## 5. Metrics

Leading = early signal. Lagging = real outcome.

| Play | Leading | Lagging |
|---|---|---|
| Intent | Idea → committed intent time | Acceptance rate; later intent changes |
| Spec | Intent → spec time | Spec rework after planning |
| Plan mode | First-pass merges; plan → merge time | Rework; diff matches plan |
| `CLAUDE.md` | Repeated mistakes | New joiner's time to first PR |
| Skills | Policy change → skill update time | Policy findings in review |
| Parallel work | Sessions per engineer; steering vs waiting | Merges per week vs rework |
| Feedback loop | First-pass CI success | Review time; change failure rate |
| Evals | Pass rate; incident → eval time | Regressions caught in CI vs production |
| PR review | Time to first review; auto-resolved comments | Defects caught vs escaped |
| Hooks | Wait per gate | Violations reaching production |
| CI/CD | Failures triaged without paging | DORA metrics |
| Loop | Breach → intent time | Findings fixed; repeat incidents |
| Scans | Repos scheduled; finding → PR time | Missed vulnerabilities; findings trend |

## 6. Where to start

Arrows mean "do this first".

```mermaid
flowchart LR
  C[CLAUDE.md] --> Par[Parallel sessions]
  C --> E[Evals]
  F[Feedback loop] --> E
  C --> PR[PR review]
  S[Skills] --> Sp[Spec]
  In[intent.md] --> Sp
  PR --> CI[CI/CD]
  H[Hooks] --> CI
  CI --> Loop[Closed loop]
  PR --> Loop
  H --> Loop
  In --> Loop
  PR --> Sc[Security scans]
  H --> Sc
  In --> Sc
```

No prerequisites: `intent.md`, `CLAUDE.md`, skills, feedback loop, hooks. Plan mode needs only the repo (intent/spec and `CLAUDE.md` help).

![Original dependency graph](https://assets.claude.com/4c40f7b7577eb3ddfc1cce14a11ac6667be05c8c.png)

## 7. Self-test

1. Why does faster coding create new bottlenecks?
2. Name the artifact chain and why it matters for audits.
3. When is a skill not enough?
4. How do you stop an agent gaming its tests?
5. What may the agent do at 1σ, 2σ and 3σ?
6. Where does autonomy stop on the way to production?

**One-line summary:** commit an artifact at every stage, let it trigger the next, enforce rules in code, and keep humans on the judgment calls.
