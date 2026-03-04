# Architecture Overview

The system is built on a 7-layer procedural architecture:
1. **Agent:** `main.py` - The daemon running the core loops.
2. **Orchestrator:** `autostart.sh` - OS-level process management.
3. **Update Mechanism:** `updater.py` - SFTP polling and patch application.
4. **Integration:** `tasks/` - Selenium and HTTP interactions.
5. **Configuration:** `configs/` - Node differentiation via `.ini`.
6. **Bootstrap:** Initial VPS setup.
7. **Operations:** Centralized MySQL queue (`storage.py`).