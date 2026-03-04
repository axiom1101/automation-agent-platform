# Node Deployment Runbook

## 1. OS Preparation
Recommended OS: MX Linux or Debian (Minimal/Headless).
Ensure `python3`, `python3-venv`, and `tar` are installed.

## 2. Clone & Setup
```bash
cd /opt/
git clone <repository_url> agent
cd agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 3. Configuration
Edit the default configuration files to inject production credentials and disable demo mode:

```bash
nano configs/settings.ini
nano configs/db_config.py
```
*In `settings.ini`, ensure you set `demo_mode = False` and assign a unique `node_id` (e.g., `node_105`).*

## 4. Daemonization
Add the autostart script to the system startup applications or create a systemd service pointing to `scripts/autostart.sh`.