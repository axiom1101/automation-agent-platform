*Read this in other languages: [English](README.md), [Русский](README_RU.md).*

# Automation Agent Platform (Distributed Data Extraction)

A horizontally scalable, agent-based platform for automated web data extraction.

This repository is a **production-aware architectural showcase** based on a proprietary system operated across hundreds of KVM VPS nodes from 2019 to 2023. It demonstrates a pragmatic, sysadmin-first approach to infrastructure automation and distributed data collection.

## 🏗 Architecture & Core Features

The platform is built around a flat, procedural agent architecture designed to solve primary challenges in large-scale data extraction:

1. **Autonomous Orchestration (Pull-based OTA)**
   Nodes independently poll for updates via SFTP. A custom background daemon downloads patches, extracts them, and triggers system reboots to apply changes without manual SSH intervention.

2. **Distributed Concurrency Control (Central DB Queue)**
   To prevent task overlap across hundreds of nodes, the system utilizes a centralized database queue with `SELECT ... FOR UPDATE` row-level locking. This ensures zero data duplication during parallel scraping.

3. **Dynamic Task Allocation & Staged Rollout**
   Updates are distributed via channels (`stable`, `beta`). Config-driven execution allows seamless switching of target payloads (e.g., from `source_a` to `source_b`) for specific worker groups without cluster downtime.

4. **Adaptive Session & Rate Control Layer**
   Browser tasks integrate session rotation and IMAP-based verification (`identity/`) to ensure resilience against rate limits and strict authentication flows.

## 📂 Repository Structure

```text
.
├── configs/               # Node-specific configurations (.ini)
├── demo_cluster/          # Local demonstration environment
├── docs/                  # Architectural documentation (7-Layer Core)
├── runbooks/              # Operational guides (Deployment, Recovery)
├── scripts/               # OS-level autostart and daemonization
└── src/
    └── agent/
        ├── main.py        # Entrypoint (Worker & Updater threads)
        ├── updater.py     # OTA Update logic (SFTP Polling & Reboot)
        ├── storage.py     # State & Queue management (MySQL/SQLite)
        ├── alerting.py    # SMTP Alerting & Monitoring
        ├── identity/      # Session & Auth management (IMAP)
        └── tasks/         # Pluggable business logic
            ├── base_task.py
            ├── source_a_collector.py  # Task A (e.g., dynamic DOM parsing)
            └── source_b_collector.py  # Task B (e.g., API ingestion)
```

## 🚀 Quick Start (Local Demo Mode)

### 1. Setup Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Run Demo Nodes

```bash
# Terminal 1: Start Stable Node
python src/agent/main.py --config configs/node_01_stable.ini

# Terminal 2: Start Beta Node
python src/agent/main.py --config configs/node_35_beta.ini
```

### 3. Trigger a Staged Rollout

Modify `version_beta.txt` in the `demo_cluster/` directory.  
The Beta node detects the change, downloads the mock patch, executes the post-extract router, and simulates a safe restart, while stable nodes continue running.

## 🛡 Design Principles

- **SysAdmin-First Approach:** Procedural, easy-to-debug scripting.
- **Config-Driven Execution:** Node behavior is dictated by local `.ini` files.
- **Thread-based Concurrency:** Task loop + OTA polling running in parallel.
- **Reproducible Local Environment:** Safe mock operations for public demonstration.

## 📄 License

MIT License.
