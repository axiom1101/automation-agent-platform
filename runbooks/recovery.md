# Disaster Recovery

## OTA Update Failure
If a node downloads a corrupted `update.tar.gz` and fails to start:
1. SSH into the affected node.
2. Delete the corrupted archive: `rm /opt/agent/update.tar.gz`
3. Reset the local version tracker: `echo "0" > /opt/agent/version.txt`
4. Reboot the node. The updater will re-fetch the latest stable bundle.

## Database Lockups
If a node crashes while processing a task, the task remains locked (`status = 'processing'`).
Run the following SQL query on the central MySQL server to release orphaned tasks:
```sql
UPDATE tasks
SET status = 'pending', assigned_node = NULL
WHERE status = 'processing' AND updated_at < NOW() - INTERVAL 1 HOUR;
```