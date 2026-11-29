+++
date = '2026-11-14T12:00:00+10:00'
draft = false
title = 'Where I Trust AI in Fintech Software Delivery'
tags = ['AI', 'Fintech', 'Software Delivery', 'Trust', 'Context Engineering', 'Evals', 'Agentic AI']
summary = "How token limits, reusable capabilities and a knowledge structure changed where we trust AI."
+++

<!-- Status: point-form story. Persona decision rights are grounded in the earlier persona post. -->

- The timeline below is a conceptual progression, not a universal sequence.
- The final stage is an aspiration; our fintech proof of concept still keeps human decision gates.

```mermaid
flowchart LR
    V["Vibe coding<br/>One-off prompts<br/>Generate code"] --> P["Reusable capabilities<br/>Skills, agents, hooks,<br/>scripts and MCP tools"]
    P --> M["Meta-prompting and loops<br/>Agents draft prompts<br/>Capabilities are chained"]
    M --> C["Context engineering<br/>Curated context, token budgets<br/>Templates"]
    C --> K["Governed knowledge and harness<br/>Fresh sources, provenance<br/>Verification gates"]
    K --> D["AI-DLC across personas<br/>Lifecycle workflows and role gates<br/>HITL / OHOTL / AHOTL"]
    D --> A["Fully autonomous AI-DLC<br/>Routine lifecycle execution within policy<br/>Exceptions escalated"]

    classDef adHoc fill:#fee2e2,stroke:#b91c1c,color:#7f1d1d;
    classDef capabilities fill:#ffedd5,stroke:#c2410c,color:#7c2d12;
    classDef context fill:#dbeafe,stroke:#1d4ed8,color:#1e3a8a;
    classDef lifecycle fill:#dcfce7,stroke:#15803d,color:#14532d;
    classDef target fill:#f3e8ff,stroke:#7e22ce,color:#581c87,stroke-dasharray:5 5;

    class V adHoc;
    class P,M capabilities;
    class C,K context;
    class D lifecycle;
    class A target;
```

- Color key: 
  - red marks **ad hoc generation**; 
  - orange marks **reusable capabilities**; 
  - blue marks **context and controls**; 
  - green marks **lifecycle-wide AI-DLC**; 
  - dashed violet marks the **autonomous target**.

## Stage 1: Vibe coding

- When the first coding models reached us, there was a lot of emphasis on adopting use of AI.
- Many companies **tokenmaxxing** became the **metric**.
  - Tokenmaxxing means **treating** the **number of AI tokens** a person or team consumes as **evidence of adoption and productivity**.
  - practice of **incentivising employees** to **maximise AI token usage**, often through usage leaderboards ([IBM, 2026](https://www.ibm.com/think/topics/tokenmaxxing)).
  - LeadDev compares token usage to lines of code: both are easy to count and can look like progress, but both are disconnected. ([LeadDev, 2026](https://leaddev.com/ai/tokenmaxxing-and-the-search-for-ai-metrics-that-matter)).
- In our company the approach was more positive.
  - We encouraged people to use AI on real work.
  - There were no leaderboards and no pressure to burn tokens for their own sake.
- This was the era when vibe coding became the thing of the day.
  - In the beginning that worked quite well.
  - People used the model as a fast typewriter and a search tool that answered in prose.
- Then confidence on tools grew.
  - Developers wanted to finish faster.
  - They produced code and documents they never fully understood.
  - Some tested the output and sent it for review without being able to explain things line by line.
  - Larger changes reached the reviewer, in code and in documents, because the change passed a large set of output tests.
- That is when the pain moved from the developer to the reviewer.
- The developer stayed accountable for the intent and the Jira record.
  - The reviewer became accountable for the verification they performed.
  - What shifted was the burden of understanding and the exposure of a missed defect, not accountability itself.

## Stage 2: Reusable capabilities

- Then started the era of **Prompt engineering** as methods for **writing and organising LLM instructions** ([Anthropic, 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
- Teams also started leveraging on **extension points** for **reusable capabilities**
  - **skill and prompt files** - captured a repeated task.
  - **custom instruction** introduced a standing rule into every session.
  - **hook** ran a check at a fixed point.
  - **script** made a step deterministic.
  - **MCP tool** gave the agent a controlled way to reach an external system.
- Reusable prompts made good practice repeatable.
  - A prompt files and instructions could **capture coding conventions** and output formats so generated code and documents arrived in **a consistent form**.
  - **prompts** files were **reviewable and diff-able**. 
  - **Checks on recurring instructions** done earlier in the workflow. It **complemented code review**.
- Reuse also **amplified mistakes** when capabilities lacked ownership and review.
  - A **flawed instruction** or **hidden assumption** could lead to mistakes being repeated across many outputs.
  - A **conflicting team rule** could continue to guide generated work after the source changed.
  - A **reusable instruction** could also **conflict with current requirements** or **retrieved source material**, leaving the model **with competing directions**.
- We started treating each capability as 
- a repository artifact.
  - It has an owner, a review path and a version.
  - A hook that enforces a check is reviewed like code.
  - A skill that carries a rule is reviewed like a standard.
  - An MCP tool is granted only the access its task needs.
  - None of that gives the capability the facts it needs.
  - Governance stops a capability from becoming an unowned instruction.
  - It does not tell the agent which policy version is current.

## Stage 3: Meta-prompting and loops

- Meta-prompting **means using a prompt to create or guide other prompts** ([IBM, 2026](https://www.ibm.com/think/topics/meta-prompting)).
- This made prompts faster to create, but it did not make them reliable by default.
  - A developer could turn an idea into a polished demo in a day. The demo might impress a manager, but it would show only that **few scenarios** in **one example worked**, not that the prompt handled different **inputs**, **edge cases**, when **contexts** changes, **model**, **coding agent** changes.
  - A polished demo and detailed prompt could create false assurance: a later user might assume broader testing than had actually taken place. This resembles **automation bias**, where people make errors by relying on an imperfect automated aid ([Parasuraman and Manzey, 2010](https://doi.org/10.1177/0018720810376055)). **More precisely,** People may mistake a **popular**, **widely reused prompt** for one that has been **thoroughly tested**.
  - A flawed meta-prompt could generate a faulty reusable prompt. Chaining it or running it in a loop could repeat the same error across tasks and downstream steps.
- Scaling this safely required treating generated prompts as drafts.
- Finally if you want to test it out - Instead of writing each prompt by hand, people described a requirement to an agent or created one from **meeting recording/transcript** and asked it to draft a prompt for Copilot.
  - Some even asked for creating workflows using **principles of harness engineering** or **loop engineering**.
  - None of it is to say that we have to stop experimenting - the only thing we must realize we are possibly dealing with reduced reliability as we add more layers of stochasticiy.

## Stage 4: Context engineering

- Agents and reusable capabilities gave us repeatable ways to build. The next challenge was defining what to build and which information should guide the work.
  - We had to express the intent, requirements and constraints for each task.
  - People added instructions through conversation or attached documents for the agent to use.
- Neither approach guaranteed that the agent had the right context.
  - Conversations could grow long, making important details harder to retrieve, especially when they appeared in the middle.
  - Attached documents could be stale, irrelevant or contradictory.
  - When context exceeded the available budget, the harness or coding agent would apply a loosy compression or compaction or prune it and lose a constraint.
- These conditions increased the risk of missed requirements, conflicting decisions and confident but incorrect output.
  - Context poisoning puts an error into the context and later steps build on it.
  - Context distraction pushes the agent to repeat past behaviour instead of reasoning about the current task.
  - Context confusion lets irrelevant tools or documents pull the model toward the wrong instruction.
  - Context clash leaves it choosing between contradictory assumptions.
  - In fintech addtionally we found that 
    - large parts of the design never appeared in the end artifact.
    - many aspects of design were not considered.
    - reduce rework and token wastage 
      - Wrong use of AI had a second cost.
  - People exhausted their token allocation early in the sprint and then had to redo work that should have been right the first time. some even exhausted their tokens before the end of the sprint.
  - The encouragement to use AI did not come with a larger allocation.
  - We introduced templates that directed agents to ask users for missing information. That was our first step toward context engineering.
- I learned to ask two questions before any request.
    - The templates are placed and designed such that there is 
      - right information 
      - in the right format
      - in the right time.
- Now the real power of this approach in the way it is used now is
  - simplicity
  - easy to review.
  - completeness
  - repeatability.
  - and it has consistently produced productivity increase - we have released it to atleast 4 applications across 2 spaces.


## Stage 5: Governed knowledge and SLDC harness

- Right now its already a win as it can be used to create code with a much better and complete context to coding agent.
- The real power of this knowledge base is its extensions.
  - The content is organized into buckets for retrieval through interfaces such as a tool or a coding agent.
  - Each extension follows a well defined taxonomy and ontology. The taxonomy classifies knowledge items; the ontology defines the valid relationships between them.
  - This shared model supports exact lookup, filtered search, semantic retrieval and knowledge-graph traversal in forward, reverse and hierarchical directions.
 - The taxonomy says what a thing is. The ontology says which relationships it may have.
  - A document can link to another document. 
  - A section can sit inside a document and inside a folder through containment.
  - It cannot acquire an owner of its own without a front matter field.
- The ontology names the relationships.
  - `CONTAINS` preserves hierarchy.
  - `LINKS_TO` preserves the reason one document refers to another.
  - `HAS_PERSONA` records who a document serves.
  - `HAS_SECTION` attaches structure.
  - `EMBEDDED_WITH` records vector provenance.
  - These relationships let an agent move from a feature to the documents that explain it, and from a changed document to every section that references it.
- The AWS AI-DLC workspace gave us the hierarchy for authority.
  - `memory/` holds `org.md`, `team.md`, `project.md` and `phases/`.
  - `templates/` holds one output-format override per artifact ([AWS Spaces and Intents](https://awslabs.github.io/aidlc-workflows/guide/03-spaces-and-intents/)).
  - A more specific file overrides a general one.
  - Conflict is resolved by level before the model reads either rule.

## Stage 6: AI-DLC across personas

- Just as tempting it is to create our own AIDLC I think I am of the opinion that we shouldn't create our own Harness for this purpose. AWS has its AIDLC ecosystem.
- Development is only a part of the software delivery lifecycle.
  - Most of what we discussed above targets the developer persona.
  - This one spans from one line business intend till post production deployment fragmented deployment testing.
  - Divided the SLDC into Phases and further stages.
  - Deterministic or Orchestrated workflows connected to agent persona doing specific tasks at specific phase - reflection of our organizational personas.
  - Our knowledge and context work produced a clear gain inside this environment. 
- We are working with AWS as an active partner to develop a lifecycle that extends across all personas.
  - The scope is the full delivery process, not code generation alone.
  - This framework out of the box comes with five phases, 33 stages, 14 agents, 11 workflow profiles and a 134-event audit taxonomy ([AI-DLC workflows](https://github.com/awslabs/aidlc-workflows), [phases and stages](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/04-phases-and-stages.md)).
  - Those numbers matter because the work is represented as stages and gates rather than as a single long conversation.
  - A scope selects which stages run.
  - A regulated feature can run the full lifecycle. A bugfix runs a small part of it.
- The lifecycle also makes human involvement a choice per unit rather than a blanket rule.
  - We use three modes from our earlier work.
  - HITL means a human blocks before each significant step.
  - OHOTL means a human observes and can interrupt.
  - AHOTL means a human reviews at completion ([Fintech AI-DLC approach](/blog/ai/fintech/fintech-aidlc-approach/)).

## Stage 7: Fully autonomous AI-DLC

- This is something we are still experimenting on
- some POCs have worked. 
- We have done a usecase in one of the projects, testing has been done and thats going to production soon.
- but that doesn't necessarily prove that it would work at scale.
- we have a 
  - large number and variety of projects 
  - different workflow and process 
  - 
## References

- [What is tokenmaxxing?](https://www.ibm.com/think/topics/tokenmaxxing) — IBM.
- [What is meta prompting?](https://www.ibm.com/think/topics/meta-prompting) — IBM.
- [Tokenmaxxing and the search for AI metrics that matter](https://leaddev.com/ai/tokenmaxxing-and-the-search-for-ai-metrics-that-matter) — LeadDev.
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic.
- [Context engineering](https://weaviate.io/blog/context-engineering) — Weaviate.
- [Context rot: how increasing input tokens impacts LLM performance](https://research.trychroma.com/context-rot) — Chroma.
- [Lost in the middle: how language models use long contexts](https://arxiv.org/abs/2307.03172) — Liu et al.
- [Spaces and intents](https://awslabs.github.io/aidlc-workflows/guide/03-spaces-and-intents/) — AWS AI-DLC.
- [AI-DLC workflows](https://github.com/awslabs/aidlc-workflows) and [phases and stages](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/04-phases-and-stages.md) — AWS.
- [Fintech documentation graph specification](/blog/ai/fintech/fintech-documentation-graph-sdd/) — our taxonomy, ontology and retrieval design.
- [Fintech AI-DLC approach](/blog/ai/fintech/fintech-aidlc-approach/) — persona model, gates and decision rights.
