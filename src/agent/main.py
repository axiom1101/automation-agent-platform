import os
import argparse
import configparser
from threading import Thread
import updater

parser = argparse.ArgumentParser()
parser.add_argument('--config', type=str, default='configs/settings.ini')
args = parser.parse_args()

os.environ['AGENT_CONFIG_PATH'] = args.config

config = configparser.ConfigParser()
config.read(args.config)
ACTIVE_TASK = config.get('system', 'active_task', fallback='source_a_collector.py')

def update_thread():
    updater.run_updater_loop()

def worker_thread():
    task_path = os.path.join(os.path.dirname(__file__), 'tasks', ACTIVE_TASK)
    print(f"[WORKER] Starting active task: {ACTIVE_TASK}")
    if os.path.exists(task_path):
        exec(open(task_path, encoding='utf-8').read())
    else:
        print(f"[ERROR] Task file not found: {task_path}")

if __name__ == '__main__':
    print(f"--- Starting Agent Node (Config: {args.config}) ---")
    tr_worker = Thread(target=worker_thread)
    tr_updater = Thread(target=update_thread)

    tr_worker.start()
    tr_updater.start()

    tr_worker.join()
    tr_updater.join()