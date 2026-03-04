# Operational Context

- **OS:** MX Linux (XFCE) or Debian Minimal. Chosen for minimal background RAM usage.
- **Hardware:** 1 vCore, 1-2 GB RAM KVM VPS.
- **Failure Handling:** If a node hangs, the OTA updater acts as a watchdog. Pushing a new version forces a hard reboot, clearing zombie Chrome processes.