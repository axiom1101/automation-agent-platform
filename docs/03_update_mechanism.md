# Update Mechanism (Pull-based OTA)

Instead of pushing code via Ansible (which fails on dynamic IPs), nodes pull updates.
- **Channels:** Nodes are assigned to `stable` or `beta` channels via `settings.ini`.
- **Polling:** The updater reads `version_{channel}.txt` on the SFTP server.
- **Application:** Updates are downloaded as `.tar.gz`. The node reboots, and the bash script extracts the payload over the existing codebase, ensuring clean memory state.
- **Smart Routing:** A `patch_router.py` inside the archive can dynamically rewrite local `.ini` configs to reassign nodes to new tasks.