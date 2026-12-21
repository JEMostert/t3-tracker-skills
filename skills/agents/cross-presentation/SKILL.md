---
name: cross-presentation
description: Use when asked for a cross-presentation or independent model review, or to suggest one when substantial changes, high impact or an uncertain assumption warrant a second opinion.
---

# Cross-presentation

Before handoff, consider what a second reviewer could catch. For a substantial change, costly failure or uncertain decision, offer a review with one concrete question. Skip routine edits and repeated offers. An offer alone never starts a reviewer or blocks delivery. Proceed below when review is requested or already authorized.

## Present the work first

Open the reviewer's brief with a short account in your own words. Give them enough context to challenge your decisions.

- **Goal.** Who needed what? Describe the original problem and what success looks like.
- **Change.** Walk through one concrete example before and after. Distinguish proposed behavior from what already works.
- **Reasoning.** Explain the consequential choice, the alternative you considered and the tradeoff you accepted.
- **Evidence.** Say what you checked, what happened and what remains uncertain. End with the question most likely to change your mind.

For example, “People reopening a project lost their filters. I now save them per project because a single global filter could hide tasks in unrelated projects. That means two windows can overwrite each other's choices. Reopening one window passed. What happens if an older window closes last?”

Include the original request, constraints and exact material to inspect. For code, give the checkout path, base and head, any relevant uncommitted or new files, and how to reach the changed behavior. For a proposal, point to the exact draft. Keep the reviewed version stable.

## Ask for an independent review

Send the presentation and materials together to one read-only T3 reviewer. Use the live default cross-presentation model tracked by [tracker](../tracker/SKILL.md) (check Tracker if not already specified in the thread). If the requested model is unavailable or conflicts with policy, ask before switching. Identify the actual model, including when a fresh reviewer uses the same model.

Ask the reviewer to check the work against the original request, challenge the approach and look beyond your closing question. When the change alters behavior or tests, ask them to scrutinize the tests (for example, using Matt Pocock's optional `test-design` skill from [mattpocock/skills](https://github.com/mattpocock/skills)): flag tests that do not earn their keep and name any concrete high-impact fault that would silently escape. For each issue, show a realistic trigger, expected and actual outcome, impact and supporting evidence. Cite the relevant location. Separate optional improvements from blockers. If nothing is wrong, say what was checked and where confidence ends.

## Resolve findings

Test each material claim. Explain what you accept or dispute and why. When a material disagreement remains after checking the evidence, give a fresh T3 review task the evidence and both arguments. If it persists, report both positions and the decision needed.

Keep review-only requests read-only. When fixes are in scope, make and verify them yourself. For substantial changes, request a fresh review with the updated version and prior findings.

Report the reviewer's conclusion, what changed your mind, what you verified yourself and any remaining risk. Make clear which version was reviewed. A missing review stays open. Review grants no publishing authority.
