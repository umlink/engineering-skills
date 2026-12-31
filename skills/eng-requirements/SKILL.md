---
name: eng-requirements
description: "Use to clarify or restate a requirement, or deepen an ambiguous or non-trivial request without expanding its scope."
disable-model-invocation: false
---

## Standalone use (local adaptation)

Restate the goal when requested or clarification is needed. Use the sharpening questions only when the request needs deeper framing or the user asks for it. A restatement alone does not require rewriting the prompt. For an implementation request, continue with the authorized task after clarifying; for analysis-only requests, do not implement. Resolve material product or preference choices with the user.

Restate in your own words what you think the user's goals are and what problem they're trying to solve.

I want a deeper version of this task, not a bigger one. Before rewriting it, do four things:

1. Say what a top professional in this field would do here that I'm not asking for.
2. Name the rawest material they would start from instead of what has already been digested for me.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.

Then rewrite my prompt to ask for exactly that.

Have the rewritten prompt ask the agent to prototype any choice an experiment can settle and recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for me to make.
