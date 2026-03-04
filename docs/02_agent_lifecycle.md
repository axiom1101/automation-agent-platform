# Agent Lifecycle

1. **Boot:** OS starts `autostart.sh`.
2. **Pre-flight:** Script checks for `update.tar.gz`. If present, extracts and overwrites files, executing `patch_router.py` if available.
3. **Execution:** `main.py` is launched, spawning two threads:
   - *Thread A (Updater):* Polls SFTP every 5-7 minutes. If a new version is found, downloads it and triggers `sudo reboot`.
   - *Thread B (Worker):* Connects to MySQL, locks a task (`SELECT FOR UPDATE`), executes the browser script, marks task as completed.