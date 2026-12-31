---
name: eng-review
description: Review a diff, module, or architecture for concrete defects and unjustified complexity (代码审查、架构评审、过度设计). Use for requested critique, not ordinary coding or a request to run acceptance checks.
---

# Review a claim against its callers

Identify the review boundary. For a diff, establish the intended base and distinguish introduced problems from pre-existing ones. For an architecture review, trace a representative change across modules and identify which dependencies it actually forces. Stay read-only for review-only requests. Do not post comments or change branches.

Start with the most consequential user-visible failure. Read only the diff and relevant callers first. Expand scope when a dependency changes the verdict. Follow a changed path from an actual caller through state changes to an observable result. Try to refute each candidate finding by checking guards, transactions, types, configuration, and tests where relevant. For stateful code, check illegal transitions, retries and shared ownership. For migrations, check remaining consumers and persisted data. Reproduce disputed behavior in isolation where permitted.

- A defect needs a reachable trigger, a violated expectation, and a consequence. Separate demonstrated failures from reasoned risks. Never report a hypothetical caller as a real one.
- A simplification needs a concrete cost and a smaller design that preserves the relevant boundary. A single implementation can still isolate an optional dependency. Trace the reader’s path through layers and show which indirection can disappear without exposing an internal dependency.
- Missing coverage alone is a verification gap. Name the untested behavior and the cheapest distinguishing test.

Report in the user's language, most consequential finding first. Anchor each in a path and line or symbol. Include how to reproduce or verify the suggested correction. Omit preferences and duplicate symptoms. If nothing survives scrutiny, say what you checked and what remains uncertain.
