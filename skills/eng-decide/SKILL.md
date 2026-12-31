---
name: eng-decide
description: Choose between engineering alternatives or assess whether an investment is justified (技术选型、方案取舍、是否值得引入). Use for a pending decision, not general explanations or routine implementation.
---

# Test the reason for a change

Name the decision and the outcome that justifies its cost. Read the relevant project principles, goals and prior decisions. Name the binding constraint or missing target. Distinguish a requested outcome from a suggested mechanism, and respect choices the user already made.

Keep doing nothing as a candidate. Compare the simplest viable options under the same workload and constraints. For a costly architectural fork, prototype only the disputed behavior. Identify the assumption most likely to reverse the recommendation. Before measuring, set a decision threshold, a regression limit and an acceptable noise level. Do not invent business targets. A binding constraint can settle the choice without a benchmark.

Start with existing traces, queries, tests, or measurements. Run the cheapest discriminating check within scope. Keep any prototype isolated. Do not implement a proposal, call a paid service, or mutate shared state on the strength of a request for advice.

If two approaches fail on the same premise, test that premise directly. If the observed effect falls within the noise, call the evidence insufficient. A slow request alone does not establish that adding a cache will help. If local data is absent, specify one measurement that would separate the causes and give conditional advice.

Lead with a verdict in the user's language. Adopt, adapt, reject, identify a human trade-off or report insufficient evidence. Give the deciding observation, reproduction steps, downside and reversal condition. Separate measurements from inference. Stop once further exploration would not change the decision. Leave no research file unless requested.
