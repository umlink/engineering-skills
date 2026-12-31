---
name: eng-review
description: Review a diff, module, or architecture for concrete defects and unjustified complexity (代码审查、架构评审、过度设计). Use for requested critique, not ordinary coding or a request to run acceptance checks.
---

# Review a claim against its callers

Identify the review boundary. For a diff, establish the intended base and distinguish introduced problems from pre-existing ones. For an architecture review, trace a representative change across modules and identify which dependencies it actually forces. Stay read-only for review-only requests. Do not post comments or change branches.

Work from the highest consequence behavior. Follow a changed path from an actual caller through state changes to an observable result. Try to refute each candidate finding by checking guards, transactions, types, configuration, and tests where relevant. Use an isolated reproduction when it would resolve uncertainty and is allowed.

- A defect needs a reachable trigger, a violated expectation, and a consequence. Separate demonstrated failures from reasoned risks. Never report a hypothetical caller as a real one.
- A simplification needs a concrete cost and a smaller design that preserves the relevant boundary. A single implementation can still isolate an optional dependency. Check what breaks if the abstraction is removed.
- Missing coverage alone is a verification gap. Name the untested behavior and the cheapest distinguishing test.

Report in the user's language, most consequential finding first. Anchor each in a path and line or symbol. Include how to reproduce or verify the suggested correction. Omit preferences and duplicate symptoms. If nothing survives scrutiny, say what you checked and what remains uncertain.
