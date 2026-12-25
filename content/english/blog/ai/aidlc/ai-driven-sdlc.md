+++
date = '2026-12-24T10:17:00+10:00'
draft = false
title = 'AI-Driven SDLC and AI-DLC: The Major Approaches Compared, and How to Choose'
tags = ['AI-DLC', 'AI SDLC', 'Agentic AI', 'Software Engineering', 'Spec-Driven Development', 'Methodology']
summary = 'A plain-language guide to AI-driven software development: AWS AI-DLC, the Anthropic, OpenAI, Google, Microsoft, GitLab and Atlassian models, spec-driven toolkits and software factories, with a worked example and an adoption plan.'
+++

Coding agents can now read a repository, change files, run the tests and open a pull request. Most teams still run them inside a process designed for people typing code by hand. The code arrives faster, then sits in a queue waiting for someone to review it.

Vendors and open-source projects have published many answers to this problem, under names such as AI-DLC, AI-native SDLC, spec-driven development and software factory. The names overlap, and some of the things being compared are not the same kind of thing at all.

This guide explains what each approach asks you to do, what it costs, and when it is worth using. It is written for engineers, tech leads and managers who have to pick something and make it work.

**How to read the claims.** Product facts were checked against the linked sources in December 2026. The Google whitepaper is described through its co-author's published summary. These tools change monthly, so check version numbers before relying on them. The strengths, costs, "best fit" notes, decision tables, examples and adoption plan are the author's judgement.

## The short version

If you only have two minutes:

- **All the approaches share one idea.** Write down what you want, let the agent build it, give the agent a check that passes or fails, and have a named person approve the risky decisions.
- **They differ in how much process they add.** A spec toolkit adds a few files per feature. AWS AI-DLC can run 33 stages.
- **For everyday feature work,** start with a light spec toolkit and good automated tests.
- **To improve an existing company process,** use Anthropic's playbook one practice at a time.
- **To get a formal audit trail,** look at AI-DLC.
- **To decide who is responsible for what,** borrow OpenAI's "Delegate, Review, Own" split. It works with everything else.
- **Leave unattended agents until last.** They depend on tests, permissions and limits that most teams have not built yet.
- **Nobody has proved which approach is best.** No source found for this guide tests them against each other in a controlled study.

## Why the old process stops working

A traditional software development lifecycle (SDLC) moves through planning, design, build, test, deployment and maintenance. Different people own the stages and pass work along through documents, tickets and approvals.

That made sense when writing the code was the slow part. Spending two weeks agreeing on requirements was reasonable if the build took three months.

Agents shorten the build far more than anything around it. Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) describes three effects:

1. **The bottleneck moves.** Planning, review, testing and deployment still run at human speed.
2. **Old controls stop matching reality.** Reading every line is hard to sustain when agents write most of the lines.
3. **Governance gets more expensive.** Exceptions still wait for weekly meetings and committees.

Here is what that looks like in practice. Suppose a developer who used to open three pull requests a week now opens twelve. The two senior engineers who review them have the same number of hours as before. Either the queue grows or the reviews get shallower. Buying a better coding tool makes this worse.

So the useful question is "what has to change around the code?", and that is what each approach below tries to answer.

## The terms, in plain words

| Term | What it means |
|---|---|
| **AI-assisted development** | A person does the work. AI helps with single tasks, such as completing a function. |
| **Agentic development** | An agent carries out a multi-step task using tools. A person directs and checks it. |
| **Vibe coding** | Prompting an agent and accepting the result with little or no checking. |
| **AI-native or agentic SDLC** | A lifecycle redesigned on the assumption that agents do much of the work in every stage. |
| **AI-DLC** | The AI-Driven Development Life Cycle: [a method published by AWS](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/) and the [open-source workflow](https://github.com/awslabs/aidlc-workflows) that implements it. |
| **ADLC** | Usually the *agent* development lifecycle: how to build and run AI agents as products. Some writers use it for building ordinary software *with* agents. See [the note on ADLC](#adlc-a-different-thing-with-a-similar-name). |
| **Spec-driven development (SDD)** | Writing a structured specification first, then having the agent build from it. |
| **Harness** | Everything around the model: instructions, tools, permissions, sandbox, hooks and monitoring. |
| **Software factory** | A pipeline where an event, such as a new issue or an alert, starts an agent without a person pressing a button. |
| **Evals** | Repeatable tests for AI behaviour, used where the output can differ from run to run. |
| **Brownfield / greenfield** | Work on an existing codebase / work on a new one. |

The pair people mix up most is **AI SDLC** and **AI-DLC**. The first is a general idea. The second is one specific method from AWS. If a colleague says "we should adopt the AI-DLC", find out which they mean before the meeting goes any further.

### ADLC: a different thing with a similar name

[IBM](https://www.ibm.com/think/topics/agent-development-lifecycle-adlc) and [Salesforce](https://www.salesforce.com/uk/news/stories/applied-ai-building-agents-playbook/) use ADLC for a method of building, testing and looking after AI agents, such as a customer service agent. Agents can behave differently from one run to the next, so testing them once before release is not enough. ADLC puts much more weight on monitoring and adjusting them afterwards.

This guide is about using agents to build software. If the software you are building *is* an agent, you will probably need both: one of the approaches below for the code, and an ADLC for the agent's behaviour.

## Four layers people confuse

Asking "should we use Claude Code or AI-DLC?" is like asking "should we use a van or a delivery schedule?" They sit in different layers, and you need a choice in each.

| Layer | The question it answers | Examples |
|---|---|---|
| **Model** | What generates the output? | Claude, GPT and Gemini model families |
| **Harness** | How does the model reach your code, tools and permissions? | Claude Code, Codex CLI, Kiro, Cursor, OpenCode, GitHub Copilot, Antigravity CLI |
| **Workflow toolkit** | Which steps and files structure one piece of work? | Spec Kit, OpenSpec, Kiro Specs, BMad Method, Conductor, Superpowers |
| **Lifecycle** | Which stages, roles and approvals take an idea to production? | AI-DLC, Anthropic's six stages, OpenAI's seven phases |

The layers combine. A team can run the AI-DLC workflow inside OpenCode with a Claude model, for example.

Some products cover two layers. Kiro is a harness with a workflow toolkit built in.

## The loop underneath all of them

Remove the branding and nearly every approach here runs the same loop.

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

Three habits make the loop work.

**Write things down in files.** A chat history disappears or gets too long to use. If the intent, the specification and the plan are files in version control, tomorrow's session or a new colleague can pick up where you stopped.

**Give the agent a check it can run.** Without one, the agent stops when the work *looks* finished, and you become the test suite. With a test, a build or a screenshot comparison, it can find and fix its own mistakes. [Claude Code's best practices](https://code.claude.com/docs/en/best-practices) make this one of their central points.

**Keep people on the decisions that carry risk.** The approaches disagree about how many approvals you need and where they belong. That disagreement is most of what separates them.

## One small task, worked through

Definitions only go so far, so here is a made-up task taken through the loop:

> Attackers are flooding our password reset page with requests. Limit how often someone can ask for a reset email.

### What goes wrong without a process

You type "add rate limiting to password reset". The agent writes something plausible. It limits by IP address, so everyone in one office shares a limit. It returns an error that reveals whether an email address has an account. The tests pass, because the agent wrote tests for what it built.

None of that is a coding error. The agent filled gaps in the request with guesses.

### Step 1: intent

A short file says what is wanted and why. The person who has the problem should be able to write or correct it.

```markdown
# Intent: limit password reset requests

## Problem
Bots are sending thousands of reset requests. Customers get unwanted
emails and our email bill is rising.

## Outcome
Nobody receives more than a few reset emails an hour, and real users
can still reset their password.

## Constraints
- Never reveal whether an email address has an account.
- People in the same office must not block each other.

## Open question
- Should support staff be able to lift the limit for a customer?
```

### Step 2: specification

The agent asks questions, and the answers become testable statements.

```markdown
# Spec: password reset limits

1. An email address can receive at most 3 reset emails in 60 minutes.
2. A request over the limit gets the same response as a normal
   request, and no email is sent.
3. Unknown addresses get the same response as known ones.
4. Every blocked request is logged without the full email address.
5. If the rate-limit store is unavailable, the request is allowed
   and an alert is raised.

Out of scope: a support override. Tracked separately.
```

Item 5 is the most valuable line here. Whether to allow or refuse requests when the store fails is a business decision with security consequences. Without a spec, the agent would have made that choice without telling anyone.

### Step 3: plan

```markdown
# Plan

1. Write failing tests for spec items 1 to 5.
2. Add a limiter to the reset service, using the existing Redis client.
3. Add the log event and the alert.
4. Run the full test suite and the linter.

Files: reset_service, limiter, alerts config
Not touched: login, sign-up, email templates
```

A reviewer can read this in two minutes and catch a wrong turn before any code exists.

### Step 4: build, check, review

The agent writes the tests, makes them pass and reports the commands it ran. A second agent session that has not seen the first conversation compares the change with the spec. Then a person reviews it. Because this touches authentication, the person reads all of it.

For a task this size, the whole process is three short files. The approaches below mainly differ in how they formalise these steps, who approves them, and what happens before and after.

## The files you will end up with

Different approaches use different names for much the same set of files.

| File or record | What it is for | Names you will see |
|---|---|---|
| **Project instructions** | Commands, conventions and known traps | `AGENTS.md`, `CLAUDE.md`, a "constitution" |
| **Intent** | The problem and the outcome wanted | `intent.md`, an issue, a proposal |
| **Specification** | What the change must do | `spec.md`, `requirements.md` |
| **Design** | The technical approach and its trade-offs | `design.md` |
| **Plan or tasks** | Ordered steps the agent can carry out | `plan.md`, `PLAN.md`, `tasks.md` |
| **Review policy** | The rules a review must apply | `REVIEW.md` in Anthropic's playbook |
| **Verification record** | Proof that checks ran | Test output, build logs, eval results |
| **Review findings** | What was found and who approved | Pull request comments, audit trail |
| **Lessons** | What the team learned | Incident notes, eval cases, rule updates |

`REVIEW.md` is easy to misread. In Anthropic's playbook it holds the *policy* for reviews. The findings from each review belong in the pull request.

You do not need all nine. For a small team, project instructions, a spec for non-trivial work, and normal pull requests go a long way.

### Keep the instruction file short

The common mistake is to turn `AGENTS.md` into an encyclopedia. OpenAI's Codex team [tried one large file](https://www.openai.com/index/harness-engineering) and gave up on it. It crowded out the actual task, went out of date and was hard to verify. They moved to roughly 100 lines that point to a structured `docs/` folder.

Before adding a line, ask whether the agent could find it by reading the code. If so, leave it out. A useful file looks something like this:

```markdown
# Commands
- Install: pnpm install
- Test one file: pnpm vitest run path/to/file.test.ts
- Check types: pnpm tsc --noEmit

# Things the code will not tell you
- src/legacy is still live. Do not copy its patterns.
- Integration tests need DATABASE_URL. See .env.example.
- Database migrations need approval from the platform team.
```

## The lifecycle models

These cover the whole path from idea to production, or most of it.

### AWS AI-DLC

**In one sentence:** the AI proposes a plan and asks questions, people approve, and that pattern repeats at every step.

AWS [introduced AI-DLC](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/) in July 2025. It argues that two common habits give poor results: using AI only for small isolated tasks, and letting AI build whole applications with nobody involved. AI-DLC aims for the space between them.

The original method has three phases:

| Phase | What happens |
|---|---|
| **Inception** | AI turns a business goal into requirements, stories and units of work. The whole team checks its questions and proposals together, which AWS calls Mob Elaboration. |
| **Construction** | AI proposes the architecture, domain models, code and tests. The team settles technical questions as they come up, which AWS calls Mob Construction. |
| **Operations** | AI uses what was learned earlier to manage infrastructure and deployments, with the team overseeing it. |

Two new words come with it. A **bolt** replaces the sprint and lasts hours or days. A **unit of work** replaces the epic.

#### The open-source workflow

The [aidlc-workflows](https://github.com/awslabs/aidlc-workflows) project turns the method into something you can install. Version 2.12.0 has 5 phases, 33 stages and 14 agents. It runs in Claude Code, Kiro, Codex CLI, Cursor, OpenCode and GitHub Copilot, and it uses the permissive MIT-0 licence.

| Phase | [Stages](https://awslabs.github.io/aidlc-workflows/guide/04-phases-and-stages/) | Covers |
|---|---|---|
| **Initialization** | 3 | Setting up the workspace and detecting whether code already exists |
| **Ideation** | 7 | Framing the idea, feasibility, scope, team and rough mockups |
| **Inception** | 9 | Reverse engineering, requirements, stories, design and delivery planning |
| **Construction** | 7 | Detailed design, code, build, tests and the CI pipeline |
| **Operation** | 7 | Deployment, environments, monitoring, incidents and feedback |

Every stage after Initialization ends with a human approval. At nearly every phase boundary, automated checks also confirm that the required documents exist and link to each other. For an existing codebase, a reverse-engineering stage documents what is already there first.

Nobody should run all 33 stages for a bug fix. You pick a [scope](https://awslabs.github.io/aidlc-workflows/guide/05-scopes-and-depth/):

| Scope | Stages | Use it for |
|---|---|---|
| `poc` | 8 | Finding out whether something is feasible |
| `bugfix` | 9 | One known defect |
| `express` | 10 | The lightest path from requirements to tested code |
| `refactor` | 10 | Improving existing code |
| `security-patch` | 10 | A security fix |
| `infra` | 15 | Infrastructure work |
| `classic` (default) | 18 | General work through Inception and Construction |
| `mvp` | 23 | A first product version, without the Operation phase |
| `workshop` | 26 | A longer guided run that includes Operation stages |
| `feature` | 33 | A production feature across the full lifecycle |
| `enterprise` | 33 | The same stages at the greatest depth, for regulated work |

These counts include the three setup stages. Some pages of the documentation leave those out, so you may see 15 for `classic` instead of 18.

**Watch out for the default.** AI-DLC is often described as covering "idea to operation". The default scope does not. `classic` skips Ideation, the CI pipeline stage and all of Operation. If you want the full lifecycle, you have to ask for it.

**Strengths:** the widest coverage in this guide, explicit approvals, an audit trail and real support for existing codebases.

**Costs:** a lot to learn, many documents to read and higher model usage. The main danger is approval fatigue. The default scope can ask for up to fifteen, and they protect you only if somebody reads what they are approving.

**Best fit:** large or regulated work where you must show how a business request became running software.

### Anthropic's AI-native SDLC playbook

**In one sentence:** keep the stages you know, have each one commit a file that the next one reads, and join the end back to the beginning.

Anthropic published [the playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) in August 2026.

| Stage | What the agent does | File or control |
|---|---|---|
| **Plan** | Interviews the person who has the idea | `intent.md` |
| **Design** | Writes requirements and design together, guided by company policies stored as skills | `spec.md` |
| **Build** | Proposes a plan before touching any code | `plan.md`, then code and tests |
| **Test** | Runs tests, builds and screenshot checks before a person looks | A pass or fail result |
| **Deploy** | Reviews pull requests against a written policy | `REVIEW.md`, hooks and branch protection |
| **Maintain** | Diagnoses tickets, alerts and unusual metrics | A new `intent.md` |

People stay in charge at clear points. A product owner accepts the intent and the spec, an engineer approves the plan, a code owner approves the pull request, and a release manager authorises production.

Two ideas are worth borrowing even if you ignore the rest.

**Autonomy that depends on the size of the problem.** A plain script, with no AI involved, watches a metric such as the test failure rate:

| How unusual is the metric? | What the agent may do |
|---|---|
| Slightly (1 standard deviation) | Nothing. It is logged. |
| Clearly (2 standard deviations) | Investigate, with read-only access |
| Severely (3 standard deviations) | Open a pull request, or run a pre-approved runbook such as a rollback |

**Tests for your agent's setup.** The playbook recommends a suite of 20 to 50 real tasks, each with checks for an acceptable result. It runs whenever someone changes the instruction file, skills or hooks. Without it, a small wording change can make the agent worse and nobody notices for weeks. Each production incident adds a new case.

The playbook also pairs early and late measurements. For Design, the early one is the time from committing `intent.md` to committing `spec.md`. The late one is how often the spec changes after building has started. If the first improves and the second gets worse, you are just writing bad specs faster.

**Where to start:** Anthropic's [companion course](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction) lists six practices that need nothing else in place: `intent.md`, planning before building, a `CLAUDE.md` file, skills, a feedback loop, and hooks as approval gates.

**Strengths:** easy to map onto an existing process, can be adopted in pieces and gives real detail about maintenance.

**Costs:** you build the policies, skills, hooks and pipelines yourself. The examples assume Claude products, though the ideas carry over.

**Best fit:** organisations that want to improve the process they have without retraining everyone in a new vocabulary.

### OpenAI's AI-native engineering team

**In one sentence:** for every phase, write down what the agent does, what an engineer checks, and what a person must decide.

OpenAI's [guide](https://learn.chatgpt.com/guides/build-ai-native-engineering-team) covers seven phases: Plan, Design, Build, Test, Review, Document, and Deploy and Maintain. The same three-way split applies to each.

| Group | Meaning | Example from the Build phase |
|---|---|---|
| **Delegate** | The agent makes the first attempt | Scaffolding, data access code, refactors and tests |
| **Review** | An engineer checks and corrects it | Performance, security and migration risk |
| **Own** | The decision stays with a person | New abstractions, architecture changes and unclear requirements |

The guide recommends an `AGENTS.md` file and a `PLAN.md` committed to the repository. It does not link files into a required chain between stages the way Anthropic's playbook does, and it does not enforce anything.

**Try this:** take one phase your team argues about, put its tasks into those three columns, and see where people disagree. An hour spent on that is often worth more than a tool evaluation.

**Strengths:** the clearest answer to "who is responsible for this?" Review and documentation are treated as real work with their own phases.

**Costs:** it is guidance. Turning it into rules and tooling is up to you.

**Best fit:** engineering leaders who need to settle responsibilities before choosing tools.

### OpenAI's harness engineering experiment

**In one sentence:** what happens if people are not allowed to write any code at all?

In February 2026, OpenAI [described an internal product](https://www.openai.com/index/harness-engineering) in which Codex wrote every line, including tests, documentation and tooling. In about five months, a team that grew from three engineers to seven merged roughly 1,500 pull requests and produced around a million lines of code.

The engineers' job became making the repository easy for agents to work in:

- **Architecture rules are enforced by tools.** Custom linters check which layers may depend on which. The error messages explain how to fix the problem, so the agent can correct itself.
- **Documentation is tested.** Automated checks look for stale or unlinked pages, and an agent opens pull requests to repair them.
- **Clean-up runs all the time.** The team first spent every Friday clearing up low-quality output. That did not scale, so they wrote their standards into the repository and scheduled agents to fix deviations.

Most review happened between agents. Human review was optional.

Be careful about copying that last part. The authors say light merge gates would be irresponsible for a team with lower throughput. They also say the results depend on tooling built for that repository, and that nobody knows how such a codebase holds up over years. The figures are OpenAI's own, about its own product.

**What to take from it:** when an agent keeps making the same mistake, change the environment. Add a check, a clearer error message or a missing document. Repeating the correction in chat fixes it once.

### Thoughtworks: guides and sensors

**In one sentence:** steer the agent before it acts, check it after it acts, and know which of your checks you can trust.

OpenAI's story is about one unusual team. For a version most teams can use, read Birgitta Böckeler's [article on harness engineering](https://www.martinfowler.com/articles/harness-engineering.html), published on Martin Fowler's site in April 2026. She sorts the controls around an agent in two ways:

| | Runs as ordinary code: fast, same answer every time | Uses AI judgement: slower, less predictable |
|---|---|---|
| **Guides** (before the agent acts) | Scripts, code generators, language tooling | Instruction files, principles, how-to notes |
| **Sensors** (after the agent acts) | Tests, linters, type checks | AI code review |

She also separates what you are trying to control. Keeping code tidy is the easiest, because the tools already exist. Checking architecture is harder. Checking that the software *does the right thing* is the hardest, and she argues that relying on tests written by the agent is not yet good enough.

**Try this:** draw that table on a whiteboard and fill in what you have. If the top right corner is full of written advice and the bottom left is nearly empty, you are relying on the agent's goodwill.

**Strengths:** practical, independent of any vendor and useful on day one.

**Costs:** it helps you think about controls. It does not define stages or roles.

**Best fit:** any team already using agents that wants to supervise them less.

### Google: from vibe coding to agentic engineering

**In one sentence:** how carefully you verify the output matters more than whether you used AI.

Google published a whitepaper, [The New SDLC With Vibe Coding](https://www.kaggle.com/whitepaper-the-new-SDLC-with-vibe-coding), in 2026. Co-author Addy Osmani's [summary](https://addyosmani.com/blog/new-sdlc-vibe-coding/) sets out the main points:

- **There is a spectrum.** Vibe coding sits at one end, agentic engineering at the other, and structured AI-assisted work in between. The right place depends on what is at stake.
- **An agent is "a model plus a harness".** When an agent does something silly, look at its setup before blaming the model.
- **The phases shrink unevenly.** Implementation can drop from weeks to hours. Requirements, architecture and verification stay slow because they need judgement.
- **Tests and evals do different jobs.** Tests suit code that should always give the same answer. Evals suit AI behaviour, and should look at both the final result and the steps taken to reach it.
- **Loose prompting is cheap today and expensive later.** The rework, security fixes and wasted tokens arrive over time. The authors say their cost comparison is illustrative and was not measured.

The summary also separates two ways of working. As a **conductor**, you guide one agent closely, which suits unfamiliar code. As an **orchestrator**, you hand over a goal and review the result later, which suits well-defined work such as migrations.

**Strengths:** good vocabulary for talking to non-engineers about risk.

**Costs:** it is a way of thinking. There is nothing to install.

**Best fit:** writing a policy on when quick prompting is acceptable and when it is not.

### Microsoft and GitHub: agentic DevOps

**In one sentence:** connect agents through the issues, pull requests and pipelines you already use.

Microsoft uses the term [agentic DevOps](https://azure.microsoft.com/en-us/blog/?p=40369) for agents that work with developers across the whole lifecycle. It is a product vision and does not come with a strict method. A [walkthrough by a Microsoft employee](https://techcommunity.microsoft.com/t5/apps-on-azure-blog/an-ai-led-sdlc-building-an-end-to-end-agentic-software/ba-p/4491896) from February 2026 shows one way to put it together:

| Step | Tool used | Where a person decides |
|---|---|---|
| Specify | GitHub Spec Kit creates the spec and tasks, which become an issue | Writes the prompt and checks the spec |
| Build | The Copilot coding agent works on a branch and opens a pull request | Reviews, sends it back or takes over |
| Check | Code quality and security scanning | Judges the findings |
| Deploy | Ordinary, deterministic GitHub Actions | Tries the running version before accepting it |
| Operate | Azure SRE Agent watches logs and metrics | Approves fixes |

After an incident, an agent opens an issue explaining what happened, and that issue can go back to the coding agent.

Notice that the deployment step uses no AI. A deployment should do the same thing every time, so a normal pipeline is the right tool.

The author is open about the weak points. The coding agent works without input until review, which can give poorer results than working alongside it. Automatic fixes can also hide the real problem, or leave the live environment different from what the code describes.

**Strengths:** little new process if you already work in GitHub and Azure, and it reuses existing permissions and audit logs.

**Costs:** you assemble the pieces, and you become more dependent on one vendor.

**Best fit:** teams already on GitHub that want to extend their current pipeline.

### GitLab Duo Agent Platform

**In one sentence:** the same idea as GitHub's, for teams whose issues, code and pipelines live in GitLab.

GitLab made its [Duo Agent Platform](https://about.gitlab.com/blog/gitlab-duo-agent-platform-is-generally-available/) generally available in January 2026 for Premium and Ultimate customers. It includes ready-made agents for jobs such as planning and security analysis. It also has **flows**, which chain agents together. One flow turns a well-described issue into a merge request, another reviews code, and others help with broken pipelines.

GitLab's argument matches the starting point of this guide: writing code faster only helps if the rest of delivery keeps up.

**Strengths:** the agents can see issues, merge requests, pipelines and security findings in one place.

**Costs:** it is a product, so you still have to decide on your specs, approvals and responsibilities.

**Best fit:** teams already committed to GitLab.

### Atlassian: one playbook for engineering, one for product

**In one sentence:** faster coding achieves little if product, design and engineering still wait for each other.

Atlassian has published two playbooks that are easy to mix up.

**The [AI SDLC playbook](https://www.atlassian.com/blog/ai-at-work/ai-sdlc-transformation-playbook)** is about software delivery. It names two foundations, context and measurement, and five workflows to change: planning, design, development, review and maintenance. Its advice is sensible: connect your organisational knowledge, set up measurement before you scale, go deep on one stage first, keep people in charge of judgement, and update roles and rituals along with the tools.

**The [AI product development lifecycle (PDLC) playbook](https://www.atlassian.com/blog/guides-research/ai-product-development-lifecycle-playbook)**, from November 2026, covers product and design as well. It offers three lessons:

- Spend human attention where it changes the outcome.
- Let context travel with the work, so decisions and lessons are not lost at each handover.
- Let more people and agents contribute, while experts remain accountable for quality.

Atlassian reports that its own issue cycle time fell from 11.5 to 6.7 days, and that median cycle time for experiments fell by 72% in internal pilots. It also gives a figure of ten times faster feature delivery, which it labels an estimate. All of these are a vendor describing its own teams. Treat them as a sign of what might be possible, not as a forecast for yours.

**Strengths:** deals with delays outside engineering, which most of the other models barely mention.

**Costs:** broad principles, and examples that lean on Atlassian's own products.

**Best fit:** organisations where work spends more time waiting between departments than being built.

## Spec-driven toolkits and working methods

A lifecycle tells you which stages exist. A toolkit helps you get through one feature on a Tuesday afternoon. You can use any of these on its own or underneath a lifecycle model. For the underlying method, see [Spec-Driven Development With AI]({{< relref "blog/ai/spec-driven-development.md" >}}).

| Toolkit | How a piece of work flows | Good at | Watch out for |
|---|---|---|---|
| [**GitHub Spec Kit**](https://github.com/github/spec-kit) | Constitution, specify, plan, tasks, implement, converge | Thorough, customisable, works with many agents | Several files and steps for every feature |
| [**OpenSpec**](https://github.com/Fission-AI/OpenSpec) | Explore, propose, apply, archive | Light, built for existing codebases | Stops at the code change |
| [**Kiro Specs**](https://kiro.dev/docs/specs/) | Requirements, design, tasks | Built into the product, runs tasks in parallel | Tied to Kiro |
| [**BMad Method**](https://github.com/bmad-code-org/BMAD-METHOD) | Specialist agents plan, one agent coordinates the build | Clear roles, sizes the planning to the work | More concepts, and a recent major rebuild |
| [**Conductor**](https://developers.googleblog.com/evolving-spec-driven-development-conductor-now-supports-antigravity/) | Set up context, write a spec and plan, implement | Keeps context in the repository | Older guides describe the previous version |
| [**Superpowers**](https://github.com/obra/superpowers) | Brainstorm, plan, build test-first, review | Strong engineering discipline | Has firm opinions about how you work |
| [**Compound Engineering**](https://github.com/EveryInc/compound-engineering-plugin) | Brainstorm, plan, work, review, compound | Turning lessons into reusable knowledge | Captured lessons need pruning |

### GitHub Spec Kit

You begin with a **constitution**, a short set of project principles. Each feature then goes through specify, plan, tasks and implement. The [full path](https://github.github.com/spec-kit/reference/agentic-sdd.html) adds optional steps to clarify requirements, generate checklists and look for contradictions.

The last step, **converge**, compares the finished code with the spec and adds tasks for whatever is missing. You repeat implement and converge until nothing is left. It addresses a familiar problem: an agent announcing that it has finished when it has done 80% of the work. Spec Kit also has a separate process for bug fixes.

**Choose it if** you want structure and several people will read the documents.

### OpenSpec

Each change gets its own folder with a proposal, specs, a design and a task list. When the change ships, it is archived and the main specs are updated. Over time you build an accurate description of the system without ever stopping to document all of it.

It has no rigid gates, and you can edit any document at any point. Version 2 renamed the commands, so a tutorial that uses `/opsx:propose` is describing version 1. The current form is `/openspec-propose`.

**Choose it if** you have an existing codebase and dislike ceremony.

### Kiro Specs

Kiro writes three files: `requirements.md`, `design.md` and `tasks.md`. You normally approve each before the next begins. There are useful variations:

- **[Design-first](https://kiro.dev/docs/specs/feature-specs/)** starts with the technical design and works back to requirements. It suits strict performance or compliance limits.
- **Bugfix specs** record the current behaviour, the expected behaviour and what must *not* change. That third heading is a good idea in any tool.
- **[Quick Spec](https://kiro.dev/docs/specs/quick-spec/)** asks its questions up front and writes all three files with no approvals in between.

**Choose it if** your team already uses Kiro.

### BMad Method

BMad gives you named specialist agents for areas such as analysis, product, design and architecture. Small changes go straight to build, and larger ones get fuller planning.

[Version 7](https://github.com/bmad-code-org/BMAD-METHOD/releases) arrived at the end of November 2026 and was a major rebuild. One agent now handles planning and tickets, another coordinates building and review, and the other specialists coach you through documents. Some commands were renamed. Guides written for version 6 will confuse you.

**Choose it if** you want the discipline of separate product, architecture and development roles but do not have a person for each.

### Conductor

Google released Conductor in December 2025 as an extension for Gemini CLI. Two things have changed since, and many articles have not caught up:

- In July 2026 it [became a plugin](https://developers.googleblog.com/evolving-spec-driven-development-conductor-now-supports-antigravity/) that also works with Antigravity CLI, Claude and other tools.
- In June 2026 Gemini CLI [stopped serving](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) free, Google AI Pro and Google AI Ultra users, who were directed to Antigravity CLI. Access through paid API keys continued.

It still keeps product context, specs and plans as Markdown in your repository. You can now talk to it normally without memorising a command sequence, and the older commands still work.

**Choose it if** you work with Google's tools and want context shared across the team.

### Superpowers

Superpowers is a set of skills that guide the agent through brainstorming, planning, test-first development and review. It insists on writing a failing test first, and code written before its test is deleted. Work happens in a separate git worktree, and a review checks the result against the plan. The amount of paperwork shrinks for smaller tasks, but the agent still has to get your approval of the design before it starts building.

**Choose it if** the agent's code works but the engineering habits behind it are poor.

### Compound Engineering

Compound Engineering comes from Every, a company that runs several products with mostly one-person engineering teams. The loop will look familiar except for the final step, **compound**: write down what you learned where the next run will find it. Its authors [suggest](https://every.to/guides/compound-engineering) spending about 80% of your time on planning and review, and 20% on the rest.

**Choose it if** you keep correcting the same mistakes.

### The Ralph loop

This one is a technique, and it is almost comically simple. You put an agent in an endless loop and give it the same prompt every time. Each pass starts with a clean memory, picks the next task from a written plan, does it and exits. Geoffrey Huntley came up with it in 2025 and named it after Ralph Wiggum from *The Simpsons*.

It works because long sessions tend to go wrong as the conversation fills up. Starting fresh each time avoids that, and the plan and the code carry the memory. The drawback, as [Thoughtworks notes](https://www.thoughtworks.com/en-us/radar/techniques/ralph-loop), is cost: every pass has to read everything again.

**Choose it if** the work is long, repetitive and easy to check, such as moving hundreds of tests to a new framework. Run it in a sandbox with a spending limit. Do not use it when "finished" is a matter of opinion.

### Others you may come across

Get Shit Done (GSD), Spec Kitty and Tessl also appear in comparisons. This is a crowded area, and one [2026 article](https://medium.com/@visrow/spec-driven-development-is-eating-software-engineering-a-map-of-30-agentic-coding-frameworks-6ac0b5e2b484) maps more than 30 frameworks. You do not need to evaluate them all. Pick one that fits your codebase, try it on two real changes, and move on if it gets in the way.

## Software factories: when nobody presses start

Everything so far assumes a person begins the work. In a software factory, an event does.

```mermaid
flowchart LR
    T[Trigger] --> Q[Issue or spec]
    Q --> A[Agent in isolated workspace]
    A --> C[Checks and policy gates]
    C -->|Pass| R[Pull request or diagnosis]
    C -->|Fail| A
    R --> H[Human review by risk]
    H --> M[Merge or release]
    M --> O[Operate and observe]
    O -->|Incident or feedback| T
```

Imagine a security scanner flags an outdated library at 2 a.m. An agent creates a branch, updates the library, runs the tests, fixes a call that changed, and opens a pull request. Someone reviews it over coffee. That is a small, sensible factory.

### How far teams have taken it

| Level | Who reviews the code? | Example |
|---|---|---|
| **Unattended, then reviewed** | A person reviews every change | Stripe's Minions |
| **Mostly automated** | Mainly other agents, with people stepping in when needed | OpenAI's harness engineering project |
| **"Dark" factory** | Nobody | StrongDM |

[**GitHub Agentic Workflows**](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available) became generally available in October 2026. You describe a job in Markdown, and it is compiled into a GitHub Actions workflow. Common jobs are sorting issues, investigating failed builds, updating documentation and writing tests. The safety defaults are worth copying whatever tool you use: agents get read-only access, run in a sandbox behind a firewall, can make only pre-declared kinds of change, and have those changes scanned before they are applied.

**Stripe** is the most useful example for an established company. Its internal agents, called [Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents), were producing more than a thousand merged pull requests a week in February 2026. An engineer describes a task in Slack, and the agent works alone until a pull request is ready. Three details explain why this is less reckless than it sounds:

- Each run gets its own machine, cut off from production and from the internet.
- The agent gets at most two rounds of the full test suite. If the tests still fail, it stops and a person takes over.
- A person reviews every pull request.

Stripe already had fast, disposable development machines and good automated checks for its human engineers. The agents inherited them.

**StrongDM** went furthest. In February 2026 its three-person AI team described a factory in which people neither write nor review code ([Simon Willison's account](https://simonwillison.net/2026/feb/7/software-factory/)). They replaced code review with two things:

- **Hidden scenarios.** Descriptions of how a customer would use the product, kept where the coding agents cannot see them. An agent cannot tailor its code to a test it does not know about.
- **Copies of outside services.** Working imitations of products such as Okta, Jira and Slack, so thousands of scenarios can run safely every hour.

The team also suggested that spending less than $1,000 a day on tokens per engineer leaves room for improvement. Few budgets will survive that advice.

There is a serious objection too. A [Stanford Law commentary](https://law.stanford.edu/2026/02/08/built-by-agents-tested-by-agents-trusted-by-whom/) points out that when AI judges whether AI-written code is satisfactory, the same kind of technology is marking its own work. StrongDM makes security software, which makes the question of who is accountable harder to ignore.

For most teams, the hidden scenarios are the part to copy. Removing human review is not.

### What a factory needs first

| Control | Why it matters when nobody is watching |
|---|---|
| **Clear input** | The agent cannot ask what you meant. |
| **Isolated workspace** | A bad run damages a branch, not production. |
| **Reliable checks** | Checks decide what counts as acceptable. Flaky tests make them worthless. |
| **Minimal permissions** | The agent can misuse only what it can reach. |
| **Stop conditions** | Limits on time, money and retries prevent an expensive night. |
| **Review by risk** | A person approves anything that is hard to undo. |
| **Audit record** | You can answer "what started this, what changed and who approved it?" |

**A security trap.** If the public can open issues and an issue can start an agent, then strangers can write instructions for your agent. This is called prompt injection. Treat text from issues, emails and web pages as untrusted. Never give an agent that reads such text access to secrets *and* the ability to send data out. The security section below has more.

**Good first jobs:** dependency updates, repairing broken tests, documentation fixes, sorting issues and investigating failed builds.

**Poor first jobs:** anything involving payments, authentication or personal data, and anything where people still disagree about the right behaviour.

## Side by side

| Approach | What it is | Covers | What enforces it | Setup effort |
|---|---|---|---|---|
| **AWS AI-DLC** | Method and installable workflow | Idea to operation in full scopes, requirements to tested code by default | Approval gates, automated checks, audit trail | High |
| **Anthropic playbook** | Playbook | Idea to maintenance | Hooks and branch rules you set up | Medium to high |
| **OpenAI team guide** | Guidance | Planning to maintenance | Your team | Low to read, varies to apply |
| **OpenAI harness engineering** | Case study | Design to clean-up | Custom linters, tests and agent review | Very high |
| **Thoughtworks guides and sensors** | Way of thinking | Controls around the agent | Checks you build | Low to medium |
| **Google whitepaper** | Way of thinking | Whole lifecycle | Your team | None |
| **Microsoft and GitHub** | Connected products | Spec to operations | Pull requests, scanning, pipelines | Medium on GitHub |
| **GitLab Duo Agent Platform** | Product | Planning to security and delivery | Merge requests, pipelines | Medium on GitLab |
| **Atlassian AI SDLC** | Playbook | Planning to maintenance | Your organisation | Medium |
| **Atlassian AI PDLC** | Playbook | Product idea to delivery | Your organisation | High, because it crosses departments |
| **Spec Kit** | Toolkit | One feature or bug fix | Commands and checklists | Low to medium |
| **OpenSpec** | Toolkit | One change | Your agreement to the proposal | Low |
| **Kiro Specs** | Product feature | Requirements to code | Approval between phases, except Quick Spec | Low for Kiro users |
| **BMad Method** | Framework | Planning to reviewed code | Agent roles and workflows | Medium |
| **Conductor** | Toolkit | Context to code | Spec and plan review | Low to medium |
| **Superpowers** | Skills and method | Idea to reviewed code | Approval before building, test-first rules | Low |
| **Compound Engineering** | Skills and method | Idea to captured lessons | Plan and review steps | Low |
| **Ralph loop** | Technique | One long, checkable job | Your tests and limits | Low to start, high to do safely |
| **GitHub Agentic Workflows** | Automation platform | Event-driven repository jobs | Read-only default, sandbox, limited outputs | Medium |

Setup effort is an estimate from the documentation, not a measurement.

### Combinations that make sense

You will probably mix these. Some pairings that fit together:

- **Small product team:** OpenSpec for features, a short `AGENTS.md`, and pull request review.
- **Mid-sized company:** Delegate, Review, Own for responsibilities, Spec Kit for features, and GitHub Agentic Workflows for routine maintenance.
- **Regulated enterprise:** AI-DLC for major programmes, a lighter scope for fixes, and Anthropic's evals to protect the agent setup.

Avoid running two toolkits that both want to own the spec. You will end up with two versions of the truth, and the agent will follow whichever it reads first.

## How people and agents work together

The lifecycle decides the stages. You also have to decide how many agents run at once and who watches them.

| Way of working | Good for | The catch |
|---|---|---|
| **One person, one agent** | Learning, unfamiliar code, risky changes | One person can only steer so much |
| **Main agent with helpers** | Independent review, large searches | Uses more tokens |
| **Several sessions in parallel** | Separate features, each in its own [git worktree](https://code.claude.com/docs/en/worktrees) | Merge conflicts, and more for you to review |
| **A team, each with agents** | Larger products | Someone must own the points where the work meets |
| **Factory** | Routine, well-tested jobs | A wrong assumption goes unnoticed until review |

Parallel sessions feel wonderfully productive for about a day. Then you have five pull requests to read, and the bottleneck is you. A sensible limit is the number of changes you can review properly.

Before leaving an agent alone, go through the five questions in the [Claude Code guidance](https://code.claude.com/docs/en/best-practices#let-claude-run-without-you), paraphrased here:

1. Does it know what finished looks like?
2. Can it check its own work?
3. What is it allowed to touch?
4. What will stop it?
5. Where does the result go, and who signs it off?

If you cannot answer one of them, stay at the keyboard.

## Turning advice into rules

An instruction in a prompt is a request. The model will usually follow it, and "usually" is not good enough for "never touch the production database".

| Control | What it does | Strength |
|---|---|---|
| `AGENTS.md` or `CLAUDE.md` | Explains commands, conventions and traps | Advice |
| Skills and saved prompts | Describe repeatable procedures | Advice |
| Tests, type checks and linters | Give a clear pass or fail | A rule, once CI or a hook runs them |
| Hooks | Run or block something at a fixed moment | Rule |
| Permissions and sandbox | Limit files, commands, secrets and network access | Rule |
| Branch protection | Requires approval before merging | Rule |
| Time and spending limits | Stop runaway jobs | Rule |
| Audit log | Records what happened | Evidence |

A simple test helps you sort them: **if breaking this instruction once would cause an incident, make it a rule.** Everything else can stay as advice.

Keep the list of rules short. Each one will sometimes block legitimate work, and somebody has to maintain it.

## Who does what

Agents change who writes the first draft. They do not change who answers for the result.

| Role | What the job becomes |
|---|---|
| **Product owner** | States the outcome and constraints clearly enough to be checked. Approves the intent. |
| **Engineer** | Shapes the plan, judges the design, reviews the risky parts and improves the agent's setup. |
| **Tech lead** | Owns the architecture and decides what may be delegated. |
| **Security, platform and compliance specialists** | Turn their knowledge into reusable checks, so they are not a queue every change must join. |
| **Reviewer** | Checks that the change meets the intent, not only that the code looks tidy. |
| **Agent** | Drafts, builds, runs checks and reports evidence. |

Two problems deserve attention early.

**Reviewer overload.** Reviewing is tiring, and reviewing code you did not write is worse. Ask for smaller changes. Have a separate agent session do a first pass. Track how long reviews wait.

**Junior developers.** Small, simple tasks used to be how people learned, and those are the first to be delegated. If you do nothing, you will have fewer experienced reviewers in a few years. Have juniors write specs, explain agent-written changes in review, and build some things by hand on purpose.

## Security and governance

The old review question was "is this code correct?" Now you also need to ask "was the agent allowed to do this, and can we show how it happened?"

- **Grant the least access that works.** Give each agent only the repositories, tools and network access its task needs.
- **Keep secrets out of prompts and instruction files.** Use a secrets manager, and block the agent from reading files such as `.env`.
- **Decide what data the agent may see.** Customer data in a log file is still customer data when an agent reads it.
- **Vet extensions.** A community plugin, skill or MCP server can change what your agent does. Review it as you would any other dependency.
- **Keep the trail connected.** You should be able to go from a line in production back to the pull request, the spec and the person who approved it.
- **Always have a way back.** Any change that can ship quickly must be quick to undo.
- **Name a person.** "The AI did it" is not an answer for a customer, an auditor or a regulator.

Agents also bring some risks that older checklists miss. The [OWASP cheat sheet on secure coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) is a good free reference. Four of its points surprise people:

| Risk | What happens | What to do |
|---|---|---|
| **Invented packages** | An agent suggests a library that does not exist. An attacker has registered that name. | Check new packages before installing. Block very new or rarely used ones. |
| **Weakened tests** | An agent deletes a test or loosens it to make the build pass. | Have a person review test changes. Make CI flag removed tests. |
| **Poisoned instruction files** | Someone edits `AGENTS.md`, and every later session follows the new instruction. | Treat these files as security settings. Require an owner's approval to change them. |
| **Approval prompts as the main defence** | People click "allow" without reading. | Rely on a sandbox and limited permissions. Treat prompts as a backup. |

If you work under specific regulations, ask your compliance team which approvals must be made by a person and what evidence to keep. A tool's audit trail may help, but do not assume it meets your obligations.

## What the evidence says

Vendor speed claims are marketing until someone independent repeats them. The better evidence is mixed, and some of what follows also comes from companies with something to sell. That is noted where it applies.

**Surveys: faster, and less stable.** The [2025 DORA report](https://dora.dev/dora-report-2025/) drew on nearly 5,000 technology professionals. Its main conclusion is that AI amplifies what an organisation already is, good or bad. It links AI adoption with higher delivery throughput and also with more delivery instability. It finds the greatest returns in improving the surrounding system, such as internal platforms and workflows, more than in the tools.

**Company data: more output, more trouble.** Faros AI analysed systems data from about 22,000 developers in 4,000 teams. Its [2026 report](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf) found throughput rising with AI adoption. It also found review times around five times longer and more than three times as many incidents for each pull request. A [later edition](https://www.faros.ai/blog/ai-speed-trap-takeaways) reported a 76% rise in pull requests merged with no review at all. Faros sells engineering analytics, and figures like these show things happening together without proving that AI caused them.

**What engineers say: review is the bottleneck.** In a [LeadDev survey](https://leaddev.com/wp-content/uploads/2026/11/FINALL-AI-Code-Review-Report-2026.pdf) of 377 engineers and managers in autumn 2026, 45% named code review as their biggest bottleneck since adopting AI. Only 26% were very confident that they understood AI-written code as well as code written by a person. The report carries a note from a company that sells AI code review.

**Experiment one: slower.** METR ran a [randomised trial](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) with 16 experienced open-source developers in early 2025. Tasks took 19% *longer* with AI. The developers believed they had been 20% faster. They were working on large projects they already knew well, so the result does not carry over to everyone, and METR now marks it as out of date.

**Experiment two: probably faster, but unclear.** METR's [February 2026 update](https://metr.org/blog/2026-02-24-uplift-update/) used newer tools and 57 developers:

| Group | Change in time taken with AI | Confidence interval |
|---|---|---|
| Returning developers (10) | 18% less | 38% less to 9% more |
| New developers (47) | 4% less | 15% less to 9% more |

Both ranges include "no effect". METR considers the data unreliable, partly because many developers held back tasks they did not want to do without AI. That probably hides some of the benefit, so the true speedup may be larger than these numbers. METR thinks developers are probably helped more than they were a year earlier, and calls its own evidence for the size of that change very weak.

**Comparing the approaches: nothing solid.** A [2026 academic paper](https://arxiv.org/pdf/2606.04967) scored six frameworks, including Spec Kit, OpenSpec and BMad, on how completely their documentation covers the process. None was strong in every area. It was a review of documents by one rater, who also created one of the frameworks (and says so), and it measured no productivity.

What this means for you:

- **Do not trust the feeling of speed.** People in the first METR study were wrong by almost 40 percentage points.
- **Expect your results to differ** from anyone else's, including between your own teams.
- **Watch stability as well as speed.** If you ship twice as much and break twice as much, nobody will thank you.

## What to measure

Record a few numbers *before* you change anything. Without a baseline, every later discussion turns into opinions.

| Metric | What it tells you |
|---|---|
| **Lead time** | How long from approved idea to production |
| **Review wait** | Whether review is your bottleneck |
| **Rework rate** | How often changes come back for fixes |
| **Escaped defects** | Problems your customers found first |
| **First-run pass rate** | How good the agent's work is before correction |
| **Intervention rate** | How often someone has to rescue a run |
| **Cost per merged change** | Tokens, compute and review time together |

Pick three or four. Always pair a speed metric with a quality one, because either can be improved by sacrificing the other.

Do not measure lines of code, number of pull requests or tokens used. Agents can produce unlimited amounts of all three.

## How to choose

Start from the risk and shape of your work. Popularity on GitHub tells you little about fit.

| Your situation | Where to start |
|---|---|
| A prototype you will throw away | Prompt directly with a short plan |
| A small fix in well-tested code | Plan, build, run the checks. No toolkit needed. |
| Regular features on an existing product | OpenSpec or Spec Kit, with automated checks |
| An old codebase nobody fully understands | AI-DLC with reverse engineering, or Conductor's project setup |
| Everyone already uses Kiro | Kiro Specs |
| You work mainly in Google's tools | Conductor with Antigravity CLI |
| You need product and architecture discipline without the staff | BMad Method |
| The code works but engineering habits are weak | Superpowers |
| The same mistakes keep returning | Compound Engineering |
| A company process that must change gradually | Anthropic's playbook, one practice at a time |
| Everything already runs through GitHub | GitHub's coding agent and Agentic Workflows |
| Everything already runs through GitLab | GitLab Duo Agent Platform |
| You use agents but do not trust them unsupervised | Thoughtworks' guides and sensors |
| One long, repetitive, easily tested job | A Ralph loop in a sandbox |
| The product you are building is an AI agent | An ADLC, plus any approach here for the code |
| Large programmes with formal approval | AI-DLC, with a scope chosen on purpose |
| Work gets stuck between departments | Atlassian's PDLC playbook |
| Arguments about who is responsible | OpenAI's Delegate, Review, Own |
| Repetitive maintenance with strong tests | A small software factory |

Then match the amount of human review to the risk:

| Risk | Examples | Human involvement |
|---|---|---|
| **Low** | Text changes, internal scripts | Automated checks and a quick look |
| **Medium** | A normal feature in a business application | Approve the spec, then review the design, key code and tests |
| **High** | Payments, authentication, personal data, infrastructure | Approve each step, read everything, add a separate security review |

One more rule: **size the process by the damage a mistake could cause, not by the number of lines.** A one-line change to a permission check is high risk. A 2,000-line internal report page may not be.

## A twelve-week adoption plan

Adjust the timing to suit your team. The order matters more than the dates.

**Weeks 1 and 2: get ready.**
Record your baseline numbers. Make sure one command builds and tests the project, and fix or remove the flaky tests. Write a short `AGENTS.md`. If your tests are poor, stay here longer, because every later step depends on them.

**Weeks 3 to 6: run a small pilot.**
Choose one approach, one willing team, one feature and one bug fix. Have people write a line whenever the process helped or got in the way. Do not compare five toolkits at once.

**Weeks 7 to 9: turn lessons into controls.**
Look at what people kept correcting. Move each repeated correction into a test, a hook or the instruction file. Agree what is delegated, reviewed and owned. Write a one-page review policy.

**Weeks 10 to 12: compare and decide.**
Check the numbers against your baseline. Keep the steps that caught real problems and drop the ones that only produced documents. Decide whether to expand, change or stop. Stopping is a legitimate result.

**After that: try one unattended job.**
Choose something boring, such as dependency updates. Set permissions and spending limits, and keep human approval. Read every result for the first few weeks before adding a second job.

## Common mistakes

**Using the heaviest process for everything.** If fixing a typo needs a requirements document, people will work around the process, and then you have no process.

**Approving without reading.** This is the quiet failure behind most heavyweight methods. If approvals take five seconds, remove the gate or make the document shorter.

**Letting the spec go stale.** Agents believe what they read. An outdated spec is worse than none. Update it with the code, or mark it clearly as historical.

**Trusting tests because they pass.** An agent that misunderstood the requirement will write tests that confirm its misunderstanding. Compare the tests with the spec, not with the code.

**Adding agents before adding checks.** Three agents without good tests produce three times the unchecked work.

**Correcting the agent in chat again and again.** If you have said it twice, put it in a file or a check.

**Copying a famous case study.** OpenAI, Stripe and StrongDM built or already had special tooling around their experiments. Copying the headline without the tooling copies only the risk.

**Following old tutorials.** Conductor, OpenSpec and BMad all changed significantly in 2026. Check the date and version before following any guide, including this one.

## Questions people ask

**Do we need any of this if we are three people?**
You need the habits more than the frameworks: a short instruction file, a written spec for anything non-trivial, tests the agent can run, and someone reading the risky changes. Add a toolkit when that starts to feel disorganised.

**Is this just waterfall again?**
It can turn into that. The difference is the size of each cycle. A spec that takes twenty minutes and covers a day's work is not a six-month requirements phase. If your specs keep growing and feedback keeps slowing down, you are sliding back.

**Does AI-DLC replace Scrum?**
AWS renames sprints and epics, so it is meant to change how teams work. You can still use AI-DLC for the engineering and keep your planning meetings and retrospectives. Drop a meeting when it stops being useful, not because a method told you to.

**Do we have to use the vendor's own tools?**
Often not. AI-DLC, Spec Kit, OpenSpec, Superpowers and Conductor work with several agents. Kiro Specs is tied to Kiro. Anthropic's and OpenAI's guides use their own products as examples, but the practices transfer.

**How detailed should a spec be?**
Detailed enough that two people would agree on whether the result is right. Describe behaviour, limits and failure cases. Leave out implementation details unless they matter.

**Can we stop reviewing code?**
Some teams have. They built extensive alternatives first and accepted risks that are not well understood. For most products, reduce review on low-risk changes and keep it on anything involving money, access or personal data.

**What if the agent and the spec disagree?**
Stop and find out which is right. Often the spec missed something real. Fix the spec first, then the code.

## What this guide leaves out

No list like this can be complete, so here is where the line was drawn.

- **Included:** approaches that describe a way of working, have a public source you can read, and are either widely discussed or show something the others do not.
- **Coding tools on their own.** Cursor, Devin, Factory and similar products are places to run a process. Comparing them is a different article.
- **Consultancy and in-house methods.** Many large firms have their own branded version. Most follow the same loop, and few publish enough detail to assess.
- **Smaller toolkits.** Several are named above but not reviewed.
- **Prices.** They change too often to be useful here.

If someone recommends an approach that is not listed, ask five things. What does it have you write down? What checks the agent's work? Where does a person approve? What does it do after release? What happens when it fails? The answers will show you where it fits.

## Conclusion

The approaches look very different on their websites and quite similar in use. They all need clear intent, written context, automatic checks and people who answer for the result. What you are choosing is how much structure to put around those four things.

If you are unsure, do this on Monday: pick one real change, write half a page describing what "done" means, give the agent a test it can run, and read the result carefully. Notice where it went wrong. That will tell you more about which approach you need than any comparison table, including the ones above.

Start with the smallest process that controls your risk. Measure it. Add more only when something you measured says you should.

## Further reading

**On this site**

- [AI-DLC and the Agentic Development Workflow Landscape]({{< relref "blog/ai/aidlc/aidlc-research.md" >}})
- [AI-DLC: Frequently Asked Questions]({{< relref "blog/ai/aidlc-faq.md" >}})
- [AI-DLC Harness Engineer Guide]({{< relref "blog/ai/aidlc/harness-engineering.md" >}})
- [Spec-Driven Development With AI]({{< relref "blog/ai/spec-driven-development.md" >}})

**Lifecycle models**

- [AWS: AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
- [AWS: AI-DLC workflow documentation](https://awslabs.github.io/aidlc-workflows/guide/00-introduction/)
- [Anthropic: The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)
- [OpenAI: Building an AI-native engineering team](https://learn.chatgpt.com/guides/build-ai-native-engineering-team)
- [OpenAI: Harness engineering](https://www.openai.com/index/harness-engineering)
- [Birgitta Böckeler: Harness engineering for coding agent users](https://www.martinfowler.com/articles/harness-engineering.html)
- [Stripe: Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)
- [GitLab: Duo Agent Platform](https://about.gitlab.com/blog/gitlab-duo-agent-platform-is-generally-available/)
- [Addy Osmani: The new software lifecycle](https://addyosmani.com/blog/new-sdlc-vibe-coding/)
- [Microsoft: An AI-led SDLC with Azure and GitHub](https://techcommunity.microsoft.com/t5/apps-on-azure-blog/an-ai-led-sdlc-building-an-end-to-end-agentic-software/ba-p/4491896)
- [Atlassian: AI SDLC transformation playbook](https://www.atlassian.com/blog/ai-at-work/ai-sdlc-transformation-playbook)
- [Atlassian: AI product development lifecycle playbook](https://www.atlassian.com/blog/guides-research/ai-product-development-lifecycle-playbook)

**Evidence**

- [DORA: 2025 report](https://dora.dev/dora-report-2025/)
- [Faros AI: 2026 engineering report](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf)
- [LeadDev: AI code review report 2026](https://leaddev.com/wp-content/uploads/2026/11/FINALL-AI-Code-Review-Report-2026.pdf)
- [METR: 2025 developer study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- [METR: February 2026 update](https://metr.org/blog/2026-02-24-uplift-update/)
- [From Prompt to Process: a comparison of agent frameworks](https://arxiv.org/pdf/2606.04967)

**Security**

- [OWASP: Secure coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
