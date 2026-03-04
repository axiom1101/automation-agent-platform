"""
[SHOWCASE ONLY]
This script demonstrates the Post-Extract Hook pattern.
In a real production environment, this file is packed INSIDE the update.tar.gz bundle.
After extraction, autostart.sh executes this router to dynamically reassign node tasks
based on their node_id, allowing complex cluster reconfigurations without manual SSH access.
"""

import configparser
import re
import os

print("[PATCH ROUTER] Executing post-extract hook...")

config_path = os.getenv('AGENT_CONFIG_PATH', 'configs/settings.ini')
config = configparser.ConfigParser()
config.read(config_path)

node_id_str = config.get('system', 'node_id', fallback='node_0')
# Извлекаем цифры из имени ноды (например, node_35 -> 35)
match = re.search(r'\d+', node_id_str)
node_num = int(match.group()) if match else 0

# Логика маршрутизации кластера
if 1 <= node_num <= 30:
    pass # Остаются на текущей задаче (source_a_collector.py)
elif 31 <= node_num <= 60:
    # Переводим часть кластера на парсинг API
    config.set('system', 'active_task', 'source_b_collector.py')
    print(f"[PATCH ROUTER] Node {node_num} reassigned to source_b_collector.py")

# Сохраняем новый конфиг
with open(config_path, 'w') as configfile:
    config.write(configfile)

print("[PATCH ROUTER] Configuration updated successfully.")