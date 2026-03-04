# Configuration Model

Node differentiation is achieved entirely through local `settings.ini` files.
- `node_id`: Unique identifier for DB locks.
- `channel`: Determines which update payload to download.
- `active_task`: Determines which Python script in `tasks/` to execute via `exec()`.
This allows a single codebase to perform entirely different roles across the cluster.