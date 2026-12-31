---
name: eng-requirements
description: Analyze an ambiguous feature request, clarify business rules or write user stories and acceptance examples (需求分析、业务流程、需求澄清、功能验收场景). Use for defining feature behavior, not project-wide policy or a clear small edit.
---

# Resolve ambiguity before it becomes a bug

Start with the actor, their intended outcome and one example of success. Check the relevant product notes, existing flow, API and tests before asking the user. Separate confirmed requirements, current behavior, proposed defaults and open decisions. Existing code can reveal a constraint without establishing product intent.

Distinguish the user’s problem from their suggested feature. Use the project’s domain terms to restate it. Check whether an existing flow already solves it and what friction remains. Propose the smallest useful scope. Respect fixed product choices.

Find the smallest pair of plausible interpretations that produce different observable results. Pursue only differences that matter. For a state change, trace who may initiate it, which states allow it, the resulting state and effects that must happen once or never. Consider retries, concurrent actions, unauthorized access and partial failure where relevant. Surface a hidden constraint only when it changes acceptance, such as a response deadline, retention rule or accessibility need. Do not infer a policy from a benchmark.

Illustrate the boundary with concrete given / when / then examples. For “cancel an order”, contrast an unpaid order with a payment confirmed while cancellation is in flight. Ask which outcome wins and what happens to the funds if the product contract is silent. Do not invent a refund policy.

Return the smallest useful brief in the user's language. Cover the goal and non-goals, material rules, examples, and any unresolved choice with its impact and a recommendation. Use a table only if multiple transitions need comparison. Ask only questions that materially change the outcome. Continue independent work without silently deciding consequential unknowns.

For analysis-only requests, stop at the brief. When implementation is also requested, proceed on settled behavior within scope and carry the examples into tests. Save a document only when requested or required by the project.
