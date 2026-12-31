---
name: eng-build
description: Implement or refactor nontrivial behavior involving domain state, shared data, boundaries or migrations (功能开发、领域建模、跨模块重构). Skip small edits, advice-only requests and reviews.
---

# Make the valid path simple

Start from one observable outcome and the caller that needs it. Read the closest implementation and contract. If this requirement had existed from the start, what data would represent it? Compare that shape to the smallest safe change. Prefer reusing or removing code over adding a parallel path. Preserve useful isolation even with one implementation.

- Model legal states and transitions before branching. Use types or constraints to exclude impossible combinations. Validate external input once at the owning boundary. Keep domain decisions independent of transport and storage.
- Give shared state one owner. Partition independent work before serializing it. For retries, identify the operation key and atomic effect. Check both a duplicate and a conflicting request. A process-local guard cannot coordinate replicas.
- For migrations, move callers in verifiable slices. Check consumers, persisted formats and compatibility commitments before retiring the old path. Keep a bridge only while a real consumer needs it. For repeated edits use a repeatable transformation when cheaper.

Apply only relevant steps. Exercise each slice through observable behavior, including the nearest failure case. If two attempts fail for the same reason, test their shared assumption before patching again. Remove disproved fixes and unnecessary layers from your own changes. Check the final diff for unrelated edits.

Report the behavior changed, what actually passed, and any remaining exposure. Respect the requested delivery form and scope.
