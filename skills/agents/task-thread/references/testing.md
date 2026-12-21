# Shared testing

The task thread queues requests per environment. Before adding checks or claiming a shared slot, make sure each test earns its keep (optionally pair this with a dedicated test-review skill such as Matt Pocock's `test-design` from [mattpocock/skills](https://github.com/mattpocock/skills)).

Send a test delegate the environment, clone, exact commit, targeted checks and checkpoint. Run one request at a time in each shared environment. Independent environments can proceed together. Replace obsolete queued commits for the same task. Never credit an old pass to a changed head.

If a shared environment is already busy, report the owner or blocking job and requeue. Investigate missed checkpoints instead of waiting indefinitely on unrelated activity. For separate browser or migration work, keep the queue reserved until the environment is restored. The task thread root owns login and approval decisions.

Return commands, failures, skipped checks and restored checkout status. A failed restore blocks reuse. Route failures back to the implementer directly or through the task thread root.
