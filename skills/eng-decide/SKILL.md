---
name: eng-decide
description: Choose between engineering alternatives or assess whether an investment is justified (技术选型、方案取舍、是否值得引入). Use for a pending decision, not general explanations or routine implementation.
---

# Test the reason for a change

Name the decision and the outcome that justifies its cost. Check the project's real constraints. Distinguish a requested outcome from a suggested mechanism, and respect choices the user already made.

Compare the current approach and the smallest credible alternative under the same workload and constraints. Identify the assumption most likely to reverse the recommendation. State what observation would change your mind before measuring. A binding constraint can settle the choice without a benchmark.

Start with existing traces, queries, tests, or measurements. Run the cheapest discriminating check within scope. Keep any prototype isolated. Do not implement a proposal, call a paid service, or mutate shared state on the strength of a request for advice.

If the data cannot distinguish the options, bound the uncertainty. A slow request alone does not establish that adding a cache will help. If local data is absent, specify one measurement that would separate the causes and give conditional advice.

Lead with the recommendation in the user's language. Include the deciding evidence, the cost or downside, and what would reverse it. Mark estimates. Stop once further exploration would not change the decision. Leave no research file unless requested.
