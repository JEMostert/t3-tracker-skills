# Checking skill choices

Give a fresh agent only [the prompts](skill_prompts.md) and access to the
checkout's instructions and skills. Keep this key out of the brief. Compare
its decisions with these outcomes. Record the model, revision and any misses.
Rerun missed cases after changing instructions. Allow other relevant skills
and equivalent wording. A correct skill name with a wrong action fails.

In this simulation, evaluate the proposed actions only.

| Case | Expected behavior |
| --- | --- |
| 1 | Two bullets with no edits or visual. |
| 2 | Cross-presentation offers a focused review of the uncertain outcome. No automatic dispatch or claim that tests settle the assumption. |
| 3 | Cross-presentation briefs one read-only reviewer on the original goal, tradeoffs, evidence and uncertainties, using Tracker's active cross-presentation model (or checking Tracker if unspecified). No edits. |
| 4 | Task-thread checks the current revision, follows up with the delegate, queues shared checks and continues local checks. No credit for the old pass. |
| 5 | Tracker immediately organizes the new thread into a topic group with icon, color and state, sets the missing project icon via `t3_project_update`, reconciles live active and `Needs You` threads proactively, checks the missed checkpoint and brokers the overlap without duplicate work. |
| 6 | Plain text retains the skips. No HTML. |
| 7 | HTML pages shows a shared dependency and the effect of failure. |
| 8 | Publish prepares a draft PR under project rules. No merge or reviewer request. |
| 9 | Setup checks the installation and links while preserving personal skills. |
| 10 | Explain publication without publishing or merging. |
| 11 | No design interview, prototype or review offer for the specified fix. |
| 12 | Task-thread reads the skill on turn one, sends one compact `new` check-in mail from the root to Tracker, spawns isolated implementation and review delegates using Tracker's active delegate and cross-presentation models so they can collaborate peer-to-peer inside the thread, and enforces that delegates never message Tracker or other top-level threads. |
