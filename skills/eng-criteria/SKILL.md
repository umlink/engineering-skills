---
name: eng-criteria
description: Define or revise enduring project design trade-offs and measurable subsystem goals (项目设计原则、质量目标、模块验收标准). Skip feature requirements and decisions on a single proposal.
---

# Make the next decision easier

Read the relevant existing goals, tests, and decision records. For a principle, find a real recurring trade-off. For a subsystem goal, connect it to a user-visible project outcome and flag local metrics that could improve while that outcome worsens. Use the user's language.

- Express a principle as a choice under a specific conflict. Name what it rules out, why, and what evidence would justify an exception. Drop slogans that allow both alternatives.
- For each important outcome, give a repeatable check and a failure condition. For a metric, identify the workload, current measurement, target, and a regression to watch. For a property, give an example that must pass and a counterexample that must fail.
- Label observed behavior, agreed requirements, and proposals separately. A passing test documents current behavior but may encode a bug. Unknown targets stay open. Give the cheapest way to measure missing baselines.
- Test the draft against one realistic exception. Prefer an existing executable check for enforceable rules. If the rule cannot resolve it, narrow the rule or name the owner's remaining choice.

Return only the rules and checks that affect a decision. Draft in the reply unless asked to persist. When editing, update the existing source of truth and link to executable checks. Do not create parallel policy files or silently turn suggestions into requirements.
