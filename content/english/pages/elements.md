---
title: "Elements"
meta_title: "Elements"
description: "The building blocks of our articles, each shown with an example from the topics we write about."
draft: false
---

Good architecture is a small set of parts used well, and so is a good article. These are the parts we use across the blog, what each one is for and a real example of it.

{{< toc >}}

## Notices

Notices pull out what you shouldn't miss when you are skimming.

{{< notice "note" >}}
Background that helps, but that you can skip. For example, MCP stands for Model Context Protocol.
{{< /notice >}}

{{< notice "tip" >}}
Something that saves you time. Give an agent a few well-described tools before you give it many.
{{< /notice >}}

{{< notice "info" >}}
A fact to keep in mind. An LLM can give two different answers to the same question.
{{< /notice >}}

{{< notice "warning" >}}
Something that can hurt. Treat text that an agent retrieves as data, never as instructions.
{{< /notice >}}

## Diagrams

We draw a system before we explain it. This is retrieval-augmented generation in one picture.

```mermaid
flowchart TD
    Q[Question] --> R[Retrieve]
    K[(Knowledge)] --> R
    R --> C[Build the context]
    C --> M[Model]
    M --> A[Answer]
    A --> E{Eval passes?}
    E -- Yes --> S[Show the answer]
    E -- No --> R
```

Read more in [GraphRAG with Neo4j](/blog/ai/graph-rag-neo4j/).

## Code

Short examples that show one idea. Names such as `retry` appear like this inside a sentence.

```python
import time


def retry(call, attempts=3, delay=0.5):
    """Try again after a timeout, waiting longer each time."""
    for attempt in range(attempts):
        try:
            return call()
        except TimeoutError:
            if attempt == attempts - 1:
                raise
            time.sleep(delay * 2**attempt)
```

Read more in [High Availability](/blog/system_design/high-availability-microservices/).

## Tabs

Tabs hold the same idea in different forms, so you can read only the one you need. Here is one test expressed two ways.

{{< tabs >}}
{{< tab "pytest" >}}

Checks one example that you chose.

```python
def test_total_is_never_negative():
    assert total([10, 5], discount=20) == 0
```

{{< /tab >}}
{{< tab "Hypothesis" >}}

Checks a rule against many examples that it makes up.

```python
from hypothesis import given, strategies as st


@given(st.lists(st.integers(min_value=0)), st.integers(min_value=0))
def test_total_is_never_negative(prices, discount):
    assert total(prices, discount) >= 0
```

{{< /tab >}}
{{< /tabs >}}

Read more in [pytest for LLM evaluation](/blog/ai/evals/pytest/) and [Hypothesis](/blog/ai/evals/hypothesis/).

## Tables

Tables are for choices. They put the trade-off on one screen.

| Approach | Best when | Watch out for |
| --- | --- | --- |
| Prompt engineering | The model already knows enough | Results that change with small edits |
| RAG | Answers depend on your own documents | Poor retrieval, which gives poor answers |
| GraphRAG | Answers depend on how things are connected | The work of building and updating the graph |

Read more in [Context Engineering Patterns](/blog/ai/context-patterns/).

## Accordions

Accordions keep the detail close without getting in the way.

{{< accordion "What is an eval?" >}}

A repeatable test for the output of an AI system. It scores answers against rules or examples, so you can tell whether a change made things better or worse.

{{< /accordion >}}

{{< accordion "What does idempotent mean?" >}}

Doing something twice has the same effect as doing it once. It is what makes it safe to retry a payment after a timeout.

{{< /accordion >}}

{{< accordion "What is a circuit breaker?" >}}

A guard that stops calling a service that keeps failing, waits, then tests it again. It stops one failure from spreading.

{{< /accordion >}}

## Quotes

We quote the people who said it best, such as Melvin Conway in 1968.

> Any organization that designs a system (defined broadly) will produce a design whose structure is a copy of the organization's communication structure.

Read more in [Laws and Principles](/blog/soft-skills/laws/).

## Lists

Bullets are for things in any order. Numbers are for steps, such as how we approach a design question:

1. Agree what the system must do and how well.
2. Estimate the load.
3. Draw the main parts and how they talk.
4. Find what fails first and decide what happens then.

## Buttons

Buttons take you to the next step.

{{< button label="Read the blog" link="/blog/" style="solid" >}}
