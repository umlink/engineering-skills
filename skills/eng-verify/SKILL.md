---
name: eng-verify
description: Verify a fix, investigate a reproducible defect, or validate a release or performance claim with execution evidence (缺陷复现、修复验收、性能验证). Skip routine edits and general code review.
---

# Check what the user will observe

Use the agreed project goal, original workload and guardrails when available. Translate the claim into an observable pass condition and a failure witness. If the result challenges the target, flag that separately without moving the threshold. Match the original boundary, input, environment and concurrency level. A mocked handler does not exercise a multi-instance retry. State what a cheaper proxy can establish if the real surface is unavailable.

For a defect, capture the failing behavior before editing if feasible. If already fixed, use a safe isolated baseline or a negative control. Never reset a user's worktree to recover a failure. Trace the mechanism before changing code. Only fix when authorized. In verification-only work preserve the implementation.

Use the smallest check that distinguishes a genuine fix from a false pass. Repeat it against the candidate. A request for exactly one write must check the persisted count and successful response, since dropping all requests also prevents duplicates.

For performance claims, fix the decision threshold and workload before the run. Keep warm-up and environment comparable. Check equivalent outputs, successful work counts, cache state and shifted costs. Report sample size and spread. Treat an effect smaller than run-to-run variation as inconclusive. Use a profile or counters to name the limiting resource, otherwise leave the cause open.

Use disposable fixtures. A verification request does not authorize a deployment, production traffic, or writes to shared data. If a check is blocked, try independent safe checks and name the missing evidence.

Report in the user's language. For each material claim give the actual observation, a reproducible command or steps, and a verdict of passed, failed, or unverified. Redact secrets. Distinguish an observed pass from evidence that the change caused it. Do not infer production readiness from local checks.
