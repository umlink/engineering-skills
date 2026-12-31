---
name: eng-correct
description: Prevent a recurring engineering mistake or encode a requested invariant into the project (反复犯错、长期纠偏、自动化约束). Skip isolated bug fixes, ordinary feedback and style preferences.
---

# Make the mistake observable

Find the smallest real example of the failure and a valid near-neighbor. Check the correction history or supplied examples. State the invariant they support. If incidents differ, do not invent a shared rule.

Trace how the mistake reached users. Prefer the first affordable intervention that closes that path.

1. Remove the competing source of truth or route writes through one owner.
2. Express the invariant in a type, schema or existing constraint.
3. If it is statically detectable, use the existing checker with an actionable diagnostic.
4. For runtime behavior, add a focused regression at the boundary where the issue escaped.
5. Keep a short example in guidance only for the judgment that cannot be enforced.

Stop when one mechanism suffices. Check for existing enforcement that simply did not run. Avoid a new framework or a blanket restriction for one local exception.

Replay the actual mistake in an isolated fixture or disposable copy. Show that the intended check catches it for the right reason and accepts the valid case. Confirm the normal development or CI path runs the check. Never damage the working copy to demonstrate failure.

For advice only, give the proposed change and a falsifiable replay plan without editing files. When authorized to implement, report the enforcement point, observed results and remaining gaps. Label any unrun check.
