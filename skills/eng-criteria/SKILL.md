---
name: eng-criteria
description: "Use when defining or checking a task goal, scope, measurable acceptance criteria, required evidence, and real constraints before implementation."
disable-model-invocation: false
---

## Standalone use (local adaptation)

Use the same agreed done checks during implementation and final verification; do not weaken them to pass. Capture the pre-change baseline or reproduction when a comparison depends on it. Scale the framing to the task, respect explicit approval checkpoints, and do not require a separate specification or new artifact for simple work.

# Word the prompt

A prompt states the intent and the check for done. A few plain sentences can be enough; use the workflow appropriate to the task.

## Put in

- The goal. Say what is wrong or what the user wants.
- The done check. It can pass or fail. "Make it better" and a duration are not checks.
- The proof to show. Ask for the real command output, a video of the flow, the stored value, or a before and after number.
- What the user already knows. A symptom, a repro step, a log, or a link saves the agent a search.
- The real constraints. "repro first", "don't change any code yet", "zero behavior change", and "let me review before proceeding" each change what the agent does.

## Leave out

- The how. Say what to achieve, and leave the agent room to find a better way.
- A forced list of skills or steps when the agent can choose a suitable workflow.
- The user's theory of the cause, until the agent restates the problem. A stated guess narrows the search.

## Phase A: Frame

Ground first, then commit. Don't start the run until you can state:

- The definition of done as a falsifiable predicate.
- Scope, quantified: rough units and effort, plus the blockers grounding surfaced.
- The rigor level, biased high. One-way doors and high blast radius get more. Reversible low-stakes steps get less. Rigor is gates and artifacts, not "try harder".

Present the framing and tradeoffs before committing to a long run. Authorized reversible work proceeds, but a multi-hour run earns one checkpoint.
