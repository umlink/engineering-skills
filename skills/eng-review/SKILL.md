---
name: eng-review
description: "Use for adversarial review, code or design review, or finding defects and blind spots. Prove findings by running checks; review and report without applying fixes."
disable-model-invocation: false
---

## Standalone use (local adaptation)

Review directly by default. For high-risk changes, use independent reviewers only when supported and authorized; rerun their evidence yourself. State when no independent reviewer ran. For a diff review, include in-scope uncommitted changes. Keep the reviewed code unchanged. Report unavailable checks as evidence gaps, not verified findings. No verified findings does not mean the change is defect-free.

# Interrogate

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. State the intent in your own words, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in an isolated scratch directory or worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Verify each finding by rerunning its command. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.
