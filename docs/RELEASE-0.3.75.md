## Windows update reliability

- Recover an orphaned older update installer that kept the setup lock held after its app exited.
- Preserve active installers and running applications; recovery is limited to older cached update shells with no child processes.
- Record installer-lock conflicts in setup diagnostics instead of failing silently.
- Keep the verified downloaded installer for retries. Updates install silently and reopen Devura.

Release downloads are hosted exclusively on GitHub.
