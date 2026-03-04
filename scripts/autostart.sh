#!/bin/bash
# Переходим в корневую папку проекта
cd "$(dirname "$0")/.." || exit

sleep 30
echo "[SYSTEM] Checking for OTA update bundle..."

# 1. Распаковываем архив, если он был скачан перед ребутом
if [ -f update.tar.gz ]; then
    echo "[SYSTEM] Extracting update..."
    tar -xf update.tar.gz
    
    # 2. ЗАПУСКАЕМ УМНЫЙ ПАТЧ (Post-Extract Hook)
    if[ -f patch_router.py ]; then
        echo "[SYSTEM] Executing patch router..."
        python3 patch_router.py
        rm patch_router.py # Удаляем за собой мусор
    fi
    
    rm update.tar.gz
fi

sleep 10
echo "[SYSTEM] Starting Agent Daemon..."
source venv/bin/activate
python3 src/agent/main.py --config configs/settings.ini