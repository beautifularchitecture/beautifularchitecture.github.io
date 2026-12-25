+++
date = '2026-12-24T10:17:00+10:00'
draft = false
title = 'AI-Driven SDLC and AI-DLC: Every Major Approach Compared'
tags = ['AI-DLC', 'AI SDLC', 'Agentic AI', 'Software Engineering', 'Spec-Driven Development', 'Methodology']
summary = 'A guide to AI-driven software development lifecycles: AWS AI-DLC, the Anthropic, OpenAI, Google and Atlassian models, spec-driven toolkits and the software factory pattern.'
+++

Coding agents can read a repository, edit files, run tests and open pull requests. A software development lifecycle (SDLC) designed around human typing speed does not fit that way of working. Several vendors and open-source projects now publish their own answer, under names such as AI-DLC, AI-native SDLC, agentic SDLC, spec-driven development and software factory.

This guide explains each approach, compares the approaches and shows how to choose one. Product facts come from the linked primary sources as published in December 2026. The trade-offs, the decision tables and the adoption plan are the author's assessment.

## Why the traditional SDLC needs to change

A traditional SDLC has stages such as planning, design, build, test, deploy and maintenance. Different roles own the stages and hand work over through documents, tickets and approvals.

Agents shorten the build stage far more than the other stages. Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) describes three consequences:

- The bottleneck moves to planning, review, testing and deployment, which still run at human speed.
- Controls such as line-by-line human review cannot keep up once agents write most of the changes.
- Governance costs rise because exceptions still wait for meetings and committees.

An AI-driven lifecycle therefore has to redesign the work around the code, not only the writing of the code.

## The terms

| Term | Meaning |
|---|---|
| **AI-assisted development** | A person does the work and AI helps with single tasks such as code completion. |
| **Agentic development** | An agent carries out a multi-step task with tools and a person directs and checks the agent. |
| **Vibe coding** | Prompting an agent and accepting the result with little or no verification. |
| **AI-native or agentic SDLC** | A lifecycle redesigned on the assumption that agents do much of the work in every stage. |
| **AI-DLC (AI-Driven Development Life Cycle)** | [AWS's named methodology](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/) and the [open-source workflow](https://github.com/awslabs/aidlc-workflows) that implements the methodology. |
| **Spec-driven development (SDD)** | Writing a structured specification first and having the agent build from the specification. |
| **Software factory** | An event-driven pipeline where a trigger such as an issue, alert or schedule starts an agent in a controlled environment, the agent produces a change and the change passes automated checks before human review or merge. |

**AI SDLC** is a general idea. **AI-DLC** is one specific method from AWS. Keep the two terms separate when discussing a process with a team.

AWS argues that two common patterns both give poor results: AI that only assists with single tasks and AI that builds whole applications without human involvement ([AWS, 2025](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)). Every approach in this guide sits between those two extremes.

## Four layers that are often confused

Many comparisons put unlike things side by side. An AI development setup has four separate layers, and a team makes one choice in each layer.

| Layer | Question answered | Examples |
|---|---|---|
| **Model** | Which model generates the output? | Claude, GPT and Gemini model families |
| **Harness** | How does the model reach the repository, tools and permissions? | Claude Code, Codex CLI, Kiro, Cursor, OpenCode, GitHub Copilot |
| **Workflow toolkit** | Which commands and files structure one piece of work? | GitHub Spec Kit, OpenSpec, Kiro Specs, BMad Method, Conductor |
| **Lifecycle** | Which stages, roles and approvals govern delivery from idea to production? | AI-DLC, Anthropic's six stages, OpenAI's seven phases |

The layers combine. For example, a team can run the AI-DLC workflow inside OpenCode with a Claude model. Google describes the harness idea as "a model plus a harness" in [The New SDLC With Vibe Coding](https://www.kaggle.com/whitepaper-the-new-SDLC-with-vibe-coding) (see also [Addy Osmani's summary](https://addyosmani.com/blog/new-sdlc-vibe-coding/)).

## The loop shared by the approaches

The names differ, but the approaches in this guide rely on the same basic loop.

```mermaid
flowchart LR
    A[Intent] --> B[Specification]
    B --> C[Plan]
    C --> D[Implementation]
    D --> E[Verification]
    E --> F[Review and release]
    F --> G[Operation]
    G -->|Incident or feedback| A
    E -->|Check fails| D
```

Three ideas sit behind the loop:

1. **Written artifacts replace chat history.** Intent, specification and plan are files in version control, so a new agent session or a new person can continue the work.
2. **The agent gets a check that passes or fails.** Tests, builds, linters and screenshot comparisons let the agent correct its own mistakes ([Claude Code best practices](https://code.claude.com/docs/en/best-practices)).
3. **People approve the decisions that carry risk.** The approaches differ mainly in how many approvals they require and where the approvals sit.

## Artifacts and persistent context

Every serious approach stores context outside the chat window. The artifact names differ, but the purpose is the same: a later session can continue the work without guessing.

| Artifact | Typical purpose | Examples in the approaches |
|---|---|---|
| **Project instructions** | Stable rules, commands and conventions | `AGENTS.md`, `CLAUDE.md`, project constitution, workflow preferences |
| **Intent or problem statement** | The business or user outcome | `intent.md`, issue text, product context |
| **Requirements and specification** | What the change must do and what done means | `spec.md`, `requirements.md`, Conductor spec |
| **Design** | Technical approach, architecture and trade-offs | `design.md`, architecture plan |
| **Task plan** | Ordered work the agent or team can execute | `plan.md`, `tasks.md`, Conductor plan |
| **Verification record** | Evidence that checks passed or failed | Test output, build logs, eval results |
| **Review record** | Risks, findings and approval decision | `REVIEW.md`, pull request review, audit trail |
| **Operational record** | State, incidents and lessons | `STATUS.md`, incident notes, lessons file |

AI-DLC stores plans, requirements and design artifacts in the project repository so work can continue across sessions ([AWS, 2025](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)). [Conductor](https://developers.googleblog.com/conductor-introducing-context-driven-development-for-gemini-cli/) stores product context, technical context, workflow preferences, specs and plans as Markdown files in the repository. The [Anthropic playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) uses files such as `intent.md`, `spec.md`, `plan.md` and `REVIEW.md` as the handoff between stages.

## The lifecycle models

### AWS AI-DLC

[AI-DLC](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/) has the AI create a plan, ask clarifying questions and implement only after a person validates the plan. The pattern repeats for every SDLC activity.

The method definition uses three phases:

| Phase | What happens |
|---|---|
| **Inception** | AI turns business intent into detailed requirements, stories and units through Mob Elaboration. The whole team validates the AI's questions and proposals. |
| **Construction** | AI proposes a logical architecture, domain models, code and tests through Mob Construction. The team clarifies technical decisions in real time. |
| **Operations** | AI applies context from the earlier phases to manage infrastructure as code and deployments, with team oversight. |

AI-DLC also changes the vocabulary. **Bolts** are shorter work cycles measured in hours or days rather than weeks. **Units of Work** replace epics.

The [open-source workflow](https://github.com/awslabs/aidlc-workflows) (version 2.12.0 at the time of writing) expands the method into an executable process:

- [5 phases and 33 stages](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/04-phases-and-stages.md): Initialization, Ideation, Inception, Construction and Operation.
- 14 agents, including domain specialists and reviewers.
- Human approval gates, an audit trail, persistent state and team knowledge.
- Support for Claude Code, Kiro, Codex CLI, Cursor, OpenCode and GitHub Copilot.

A team does not have to run all 33 stages. A [scope](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/05-scopes-and-depth.md) selects the stages that match the work:

| Scope | Stages run out of 33 | Intended work |
|---|---|---|
| `poc` | 8 | Proving feasibility |
| `bugfix` | 9 | Fixing a specific bug |
| `express` | 10 | A light path from requirements to code and tests |
| `classic` (default) | 18 | Inception and Construction with approval at each stage |
| `mvp` | 23 | A new product without the operations stages |
| `feature`, `enterprise` | 33 | The full lifecycle |

**Strengths:** the broadest coverage of the approaches in this guide, explicit approvals, an audit record, brownfield reverse-engineering stages and process weight that changes with the scope.

**Costs:** more to learn, more documents to review and more model usage than a lightweight toolkit. The workflow adds many files to a repository.

**Best fit:** teams that need traceability from business intent to operation, especially on large or regulated work.

### Anthropic AI-native SDLC

Anthropic's [playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) keeps six familiar stages and turns the line into a loop. Each stage commits an artifact that the next stage reads.

| Stage | What the agent does | Artifact or control |
|---|---|---|
| **Plan** | Interviews the originator of an idea | `intent.md` |
| **Design** | Writes requirements and design in one session, using organisation policies encoded as skills | `spec.md` |
| **Build** | Proposes a plan in a read-only mode before editing | `plan.md`, code and tests |
| **Test** | Runs tests, builds and screenshot comparisons before a person looks | A pass or fail signal |
| **Deploy** | Reviews pull requests against a written policy | `REVIEW.md`, hooks and branch protection |
| **Maintain** | Diagnoses a ticket, alert or metric breach | A new `intent.md` that restarts the loop |

The playbook makes the feedback loop concrete. The agent is given a way to verify its own work, such as tests, a build or a screenshot comparison. The agent iterates until the check passes before a person sees the result.

The Maintain stage describes graded autonomy. A deterministic script watches a metric. A small deviation is only logged, a larger deviation starts a read-only diagnosis and the largest deviation lets the agent open a pull request or run a pre-approved runbook. A trigger such as a control-band breach, a ticket, a channel message or a schedule can invoke the agent without a person in the invocation path, and the agent's finding re-enters the pipeline as `intent.md`.

The playbook pairs each practice with measurements. For example, the Design stage tracks the time between the `intent.md` commit and the `spec.md` commit.

**Strengths:** easy to map onto an existing SDLC, adoptable one practice at a time, built from plain files and explicit about autonomous maintenance.

**Costs:** a team has to write the policies, skills, hooks and pipelines. The playbook's examples use Claude products.

**Best fit:** teams that want to evolve an existing process without adopting a new methodology or vocabulary.

### OpenAI AI-native engineering team

OpenAI's [guide](https://developers.openai.com/codex/guides/build-ai-native-engineering-team) covers seven phases: Plan, Design, Build, Test, Review, Document and Deploy and Maintain. The guide divides the work in each phase into three groups:

| Group | Meaning | Build phase example |
|---|---|---|
| **Delegate** | The agent does the first pass. | Scaffolding, data access logic and tests |
| **Review** | An engineer checks and corrects the agent's output. | Performance, security and migration risk |
| **Own** | The decision stays with people. | New abstractions and long-term trade-offs |

The guide treats delegation as the default starting point and keeps human ownership for ambiguous problems, new abstractions and long-term trade-offs. Review and documentation are separate phases, which makes the operating model clearer than a lifecycle that mentions review only in passing.

**Strengths:** the clearest statement of who is responsible for what. Review and documentation get their own phases.

**Costs:** the guide is a set of practices and checklists. The guide does not define artifacts, stage gates or a tool that enforces the process.

**Best fit:** engineering leaders who are defining responsibilities before choosing tooling.

The Delegate, Review and Own split works with any other approach in this article.

### Google: from vibe coding to agentic engineering

Google published the whitepaper [The New SDLC With Vibe Coding](https://www.kaggle.com/whitepaper-the-new-SDLC-with-vibe-coding). Co-author Addy Osmani [summarises the ideas](https://addyosmani.com/blog/new-sdlc-vibe-coding/):

- Development with agents is a spectrum from vibe coding to agentic engineering. Verification decides the position of a team on the spectrum.
- An agent is a model plus a harness. The harness includes instructions, tools, sandboxes, hooks and monitoring.
- Implementation shrinks from weeks to hours, while requirements, architecture and verification stay slow.
- Tests check deterministic behaviour. Evaluations (evals) check output and behaviour that can differ between runs.
- Cheap unstructured prompting can cost more over the life of a system through rework, security fixes and wasted tokens. The paper's cost crossover is illustrative, not measured.

**Strengths:** a useful way to think about risk, verification and cost.

**Costs:** a conceptual model, not a process that a team can install.

**Best fit:** setting policy on when loose prompting is acceptable and when engineering discipline is required.

For an installable workflow, Google announced [Conductor](https://developers.googleblog.com/conductor-introducing-context-driven-development-for-gemini-cli/), a Gemini CLI extension, as a preview in December 2025. Conductor uses a context-driven workflow: `/conductor:setup` creates product, tech-stack and workflow context; `/conductor:newTrack` creates a spec and a plan; `/conductor:implement` executes the plan. The context, specs and plans are stored as Markdown files in the repository. Conductor is designed for both new projects and existing codebases ("brownfield" projects).

### Atlassian AI product development lifecycle

Atlassian describes an AI [product development lifecycle](https://www.atlassian.com/blog/guides-research/ai-product-development-lifecycle-playbook) (PDLC), which covers product and design work as well as engineering. Atlassian states three lessons:

- Aim human attention where human attention changes the outcome.
- Keep decisions, requirements and lessons connected so that context travels with the work.
- Let more people and agents contribute while experts stay accountable for quality.

**Strengths:** treats faster coding as only one part of faster product delivery.

**Costs:** the public summary gives principles and internal pilot figures. The figures are vendor-reported and are not independent evidence.

**Best fit:** organisations where the delay is between product, design and engineering rather than inside engineering.

## Spec-driven toolkits

A toolkit structures one feature or change. A toolkit can be the working layer underneath any lifecycle model. See [Spec-Driven Development With AI]({{< relref "blog/ai/spec-driven-development.md" >}}) for the underlying method.

| Toolkit | Flow | Strengths | Costs |
|---|---|---|---|
| [**GitHub Spec Kit**](https://github.com/github/spec-kit) | Constitution, specify, plan, tasks, implement and converge. Separate processes cover bug fixing and idea assessment. | Customisable, works with many agents, MIT licence | Several steps and files for each feature |
| [**OpenSpec**](https://github.com/Fission-AI/OpenSpec) | Explore, propose, apply and archive. Each change has a proposal, specs, design and tasks. | Light, designed for existing codebases, no rigid phase gates | Covers change specification, not release or operation |
| [**Kiro Specs**](https://kiro.dev/docs/specs/) | Requirements, design and tasks. Bug fix specs and a Quick Spec without approval gates are also available. | Built into the product, runs independent tasks in parallel | Tied to Kiro |
| [**BMad Method**](https://github.com/bmad-code-org/BMAD-METHOD) | Specialist agents for analysis, product, user experience, architecture and development. Small changes go straight to build. | Role separation, scales planning to the size of the work, MIT licence | More concepts to learn |
| [**Conductor**](https://developers.googleblog.com/conductor-introducing-context-driven-development-for-gemini-cli/) | Setup context, create a track (spec and plan), implement. | Repository-stored context, brownfield support, team-shared preferences | Gemini CLI extension, preview status at announcement time |

## The software factory pattern

The approaches above describe stages. A software factory describes how work moves through those stages with little or no manual starting.

In a software factory, a trigger starts an agent run. The trigger can be an issue, a label, a schedule, a failing metric, an alert or a chat message. The agent works in an isolated environment such as a branch, worktree or container. The agent reads the stored context and specification, makes a change, runs checks and produces a reviewable result, usually a pull request or a diagnosis.

```mermaid
flowchart LR
    T[Trigger] --> Q[Issue or spec]
    Q --> A[Agent in isolated workspace]
    A --> C[Checks and policy gates]
    C -->|Pass| R[Pull request or change record]
    C -->|Fail| A
    R --> H[Human review by risk]
    H --> M[Merge or release]
    M --> O[Operate and observe]
    O -->|Incident or feedback| T
```

This pattern is the unattended end of the execution spectrum. Anthropic's [playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) describes the same shape in its Maintain stage: a trigger invokes an agent, the agent acts through gated routes and the result re-enters the lifecycle as `intent.md` or a pull request. OpenAI's [guide](https://developers.openai.com/codex/guides/build-ai-native-engineering-team) uses the related idea of delegating the first pass to an agent and keeping human review and ownership at defined points.

A software factory needs stronger controls than an interactive session because no person is watching every step.

| Control | Why a factory needs the control |
|---|---|
| **Clear input** | The agent needs an issue, spec or alert with enough context to act. |
| **Isolated workspace** | A branch, worktree or sandbox limits blast radius and makes rollback possible. |
| **Deterministic checks** | Tests, builds, linting and policy checks decide whether the output is acceptable. |
| **Permission limits** | The agent should have only the tools, secrets and write access the task requires. |
| **Stop condition** | The run needs time, cost and retry limits. |
| **Review gate** | A human approves merges or risky actions based on risk. |
| **Audit record** | The team needs to know what triggered the run, what changed and what passed. |

**Advantages:** work starts without waiting for a person, repetitive fixes can be handled quickly and every run follows the same pipeline.

**Disadvantages:** wrong assumptions can turn into code at scale, flaky tests create noise, parallel runs can conflict and operational cost can rise.

**Best fit:** well-bounded tasks with strong checks, such as dependency updates, test fixes, routine maintenance and clearly specified small features.

## Roles and human responsibilities

AI changes who does the first draft of work, but it does not remove accountability.

| Role | Responsibility in an AI-driven lifecycle |
|---|---|
| **Business or product owner** | States the outcome, constraints and acceptance criteria. Approves intent and priorities. |
| **Engineer or tech lead** | Owns architecture, risk decisions, review and final technical accountability. |
| **Domain and platform specialists** | Supply security, compliance, reliability and data constraints as reusable rules and checks. |
| **Agent** | Drafts artifacts, writes code, runs checks, proposes fixes and summarises evidence. |
| **Reviewer** | Confirms that the artifact or code meets the intent, risk and quality bar. |

AWS makes the human role explicit through Mob Elaboration and Mob Construction, where the team validates AI proposals and answers clarifying questions ([AWS, 2025](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)). OpenAI makes the split explicit with Delegate, Review and Own. The common rule is simple: the agent can draft; a named person owns the decision.

## Side-by-side comparison

| Approach | Type | Coverage | Enforcement | Setup effort |
|---|---|---|---|---|
| **AWS AI-DLC** | Methodology and installable workflow | Idea to operation | Approval gates, sensors and audit trail | High |
| **Anthropic AI-native SDLC** | Playbook | Idea to maintenance | Hooks, skills and branch protection that the team builds | Medium to high |
| **OpenAI guide** | Guidance | Plan to maintenance | Defined by the team | Low to read, variable to apply |
| **Google whitepaper** | Conceptual model | Whole lifecycle | Defined by the team | Not applicable |
| **Atlassian AI PDLC** | Playbook | Product idea to delivery | Defined by the organisation | Not applicable |
| **Spec Kit** | Toolkit | Feature, bug fix or idea | Commands and configurable quality gates | Low to medium |
| **OpenSpec** | Toolkit | Change proposal to archive | Human agreement on the proposal | Low |
| **Kiro Specs** | Product feature | Requirements to implementation | Approval between phases, except in Quick Spec | Low for Kiro users |
| **BMad Method** | Framework | Planning to build and verification | Workflows and agent roles | Medium |
| **Conductor** | Toolkit | Context to implementation | Specs and plans reviewed before implementation | Low to medium |

The setup effort column is an estimate based on the documented scope of each approach, not a measurement.

The approaches are not exclusive. One reasonable combination is OpenAI's Delegate, Review and Own split for responsibilities, a spec toolkit for daily changes, AI-DLC for large programmes and a software factory for well-bounded maintenance work.

## Execution models: how agents and people work together

The lifecycle defines the stages. The execution model defines who runs the stages and how many agents run at once. Choose the execution model separately.

| Model | How the model works | Advantages | Disadvantages |
|---|---|---|---|
| **Interactive single agent** | One person steers one session. | Simple and easy to correct | The person is the limit on throughput |
| **Agent with subagents** | The main agent delegates research or review to agents with separate context. | Independent review and less noise in the main session | More token usage |
| **Parallel sessions** | Each feature gets a separate [git worktree](https://code.claude.com/docs/en/common-workflows#run-parallel-sessions-with-worktrees) or cloud checkout. | Several changes progress at once | Merge conflicts and failures that appear only after merging |
| **Team lifecycle** | Several people each own units of work with their own agents. | Scales beyond one person | Shared contracts and integration need an owner |
| **Software factory (event-driven)** | A ticket, schedule or alert starts an agent that ends with a pull request or diagnosis. | Work starts without waiting for a person | Wrong assumptions go unnoticed until review |

Before leaving an agent unattended, answer five questions from the [Claude Code guidance](https://code.claude.com/docs/en/best-practices#let-claude-run-without-you):

1. Does the agent know what finished work looks like?
2. Can the agent check the work?
3. What is the agent allowed to change?
4. What stops the agent?
5. Who approves the result?

## The harness controls that every approach needs

A process written only in prompts is advice. A model can fail to follow advice. Rules that have no exceptions belong in tooling that runs regardless of the model's decision.

| Control | Purpose | Guidance or enforcement |
|---|---|---|
| Instruction file such as `AGENTS.md` | Commands, conventions and known traps | Guidance |
| Skills and reusable prompts | Reusable procedures and policies | Guidance |
| Tests, type checks and linters | Objective pass or fail signal | Enforcement when a hook or CI runs the check |
| Hooks | Run a command or block an action at a fixed point | Enforcement |
| Permission rules and sandbox | Limit files, commands, secrets and network access | Enforcement |
| Branch protection | Require approval before a merge | Enforcement |
| Audit trail | Record the request, the change and the approver | Evidence |
| Cost and time limits | Stop runaway agent runs | Enforcement |

Keep the instruction file short and keep the enforced rules few. Each rule needs an owner and maintenance.

## Quality, security and governance

AI-driven delivery changes the review problem. The question is no longer only "is the code correct?" The question is also "did the agent follow the right constraints?"

- **Verification before review.** Give the agent tests, build commands and checks so obvious failures are fixed before a person reviews the change.
- **Risk-based approval.** Low-risk changes can move with automated checks and a short review. High-risk changes need stronger human approval.
- **Least privilege.** An agent should only have the repository access, secrets and tools needed for the task.
- **Traceability.** Keep the issue, spec, plan, code diff, check results and approval linked together.
- **Policy as code where possible.** Put repeatable rules in tests, linters, hooks and CI rather than in chat messages.
- **Human ownership.** A person remains accountable for production impact, security decisions and data handling.

AWS AI-DLC includes explicit approval gates and an audit trail. Anthropic's playbook uses hooks, policy checks and branch protection. OpenAI's guide separates review and ownership from delegation. The mechanism differs, but the control goal is the same.

## Metrics to track

Measure outcomes, not activity. The metrics below are practical starting points; choose a small set and keep the definitions stable.

| Metric | What the metric shows |
|---|---|
| **Lead time** | Time from approved intent to production change |
| **Review time** | Time a change waits for or spends in human review |
| **Rework rate** | How often a change comes back for fixes after review or release |
| **Escaped defects** | Defects found after release |
| **Check pass rate** | Whether agent-produced changes pass tests and policy checks on the first run |
| **Human intervention rate** | How often a person has to stop, rescue or redirect an agent run |
| **Cost per accepted change** | Model, compute and review cost for changes that are actually merged |

Anthropic's [playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) recommends pairing leading indicators, such as time from intent to spec, with lagging indicators, such as whether the spec survives review.

## What the evidence says

Vendor speed claims are not independent measurements. Two sources give useful context.

The [2025 DORA report](https://dora.dev/research/2025/dora-report/), presented by Google Cloud and research partners, concludes that AI mainly acts as an amplifier of an organisation's existing strengths and weaknesses. The report places the largest returns in the surrounding system rather than in the tools.

METR ran a [randomised trial](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) with 16 experienced open-source developers and early-2025 tools. Tasks took 19% longer when AI was allowed, although the developers believed that AI had made them 20% faster.

That result is now out of date. In a [February 2026 update](https://metr.org/blog/2026-02-24-uplift-update/), METR reported raw estimates that point towards a speedup with newer tools: 18% less task time for returning developers and 4% less for new developers. Both confidence intervals include no effect. METR considers the data unreliable because many developers refused to submit work that they would have to do without AI.

Three practical conclusions follow:

- Do not rely on how fast the work feels. Measure the work.
- Expect results to differ between teams, codebases and task types.
- No source cited in this article compares the lifecycle approaches against each other in a controlled study.

## How to choose

Start with the risk of the work, not with the popularity of a tool.

| Situation | Suggested starting point |
|---|---|
| Prototype or throwaway experiment | Direct prompting with a short plan |
| Small fix in a well-tested codebase | Plan first, implement and run the checks |
| Regular feature work on an existing product | OpenSpec, Spec Kit or Conductor plus automated checks |
| Team already working in Kiro | Kiro Specs |
| Team that wants distinct product, architecture and development roles | BMad Method |
| Existing enterprise SDLC that must evolve gradually | Anthropic's playbook, one stage at a time |
| Large programme that needs traceability and formal approval | AI-DLC with a suitable scope |
| Repetitive, well-bounded maintenance work | Software factory pattern with strong checks and review gates |

Match the depth of human review to the risk as well.

| Risk | Example | Suggested human involvement |
|---|---|---|
| **Low** | Text change or internal script | Automated checks and a short review |
| **Medium** | Feature in a business application | Approval of the specification and a targeted review of design, key code and tests |
| **High** | Payments, authentication, personal data or infrastructure | Approval at each gate, full review and a separate security review |

## An adoption plan

1. **Record a baseline.** Capture lead time, review time, rework and escaped defects before changing anything.
2. **Make the checks runnable.** Give the project one command that builds and tests the code.
3. **Write the instruction file and the review policy.** Keep both short.
4. **Pilot one feature and one bug fix** with one approach.
5. **Turn repeated corrections into controls.** Move a repeated mistake into a test, a hook or the instruction file.
6. **Compare with the baseline.** Keep the steps that catch problems and remove the steps that only produce documents.
7. **Add parallel or unattended agents last,** after the checks, permissions and audit trail have proved reliable.

## Common mistakes

- **Running the heaviest process on every change.** A typo does not need requirements analysis.
- **Approving artifacts without reading them.** An unread approval is not a control.
- **Letting specifications drift.** Update the specification in the same change as the code, or mark the specification as historical.
- **Treating generated tests as proof.** A person has to confirm that the tests check the intended behaviour.
- **Adding agents before adding checks.** More agents multiply unverified output.
- **Building a factory without gates.** An unattended agent needs permissions, checks, limits and review just as much as a person does.
- **Measuring lines of code or pull requests.** Measure delivered outcomes, rework and defects.

## Conclusion

The approaches differ in breadth and formality more than in principle. All of the approaches need clear intent, written artifacts, automatic verification and accountable people.

- Choose **AI-DLC** for a defined, auditable process from idea to operation.
- Choose the **Anthropic playbook** to evolve an existing SDLC stage by stage, including autonomous maintenance.
- Use the **OpenAI** split to assign responsibility.
- Use the **Google** spectrum to decide how much verification a piece of work needs.
- Use **Conductor** when you want repository-stored context, specs and plans in a Gemini CLI workflow.
- Use the **Atlassian** lessons when the delay sits outside engineering.
- Use a **spec-driven toolkit** for the day-to-day structure of features and changes.
- Use a **software factory** only for well-bounded work that can pass strong automated checks.

Begin with the smallest process that controls the risk, measure the result and add structure only where the measurements show a need.

## Further reading

- [AI-DLC and the Agentic Development Workflow Landscape]({{< relref "blog/ai/aidlc/aidlc-research.md" >}})
- [AI-DLC: Frequently Asked Questions]({{< relref "blog/ai/aidlc-faq.md" >}})
- [AI-DLC Harness Engineer Guide]({{< relref "blog/ai/aidlc/harness-engineering.md" >}})
- [Spec-Driven Development With AI]({{< relref "blog/ai/spec-driven-development.md" >}})
- [AWS: AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
- [Anthropic: The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [OpenAI: Building an AI-native engineering team](https://developers.openai.com/codex/guides/build-ai-native-engineering-team)
- [Google: Conductor](https://developers.googleblog.com/conductor-introducing-context-driven-development-for-gemini-cli/)
- [Atlassian: AI product development lifecycle playbook](https://www.atlassian.com/blog/guides-research/ai-product-development-lifecycle-playbook)
