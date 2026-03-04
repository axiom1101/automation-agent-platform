import time
import storage

print("[WORKER B] Starting Lightweight API Ingestion Task (Source B)...")

while True:
    task = storage.get_next_task()

    if not task:
        print("[WORKER B] No pending API tasks. Sleeping...")
        time.sleep(10)
        continue

    target_url = task['url']
    task_id = task['id']
    print(f"[WORKER B] Fetching JSON payload from {target_url}")

    # Имитация быстрого запроса без Selenium
    time.sleep(1)

    print(f"[WORKER B] Data saved successfully. Marking task #{task_id} as completed.")
    storage.mark_task_completed(task_id)