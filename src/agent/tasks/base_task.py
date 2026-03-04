# Базовый шаблон для будущих парсеров.
# В процедурной архитектуре служит скорее как документация интерфейса воркера.

def run_collector():
    """
    Точка входа для любого нового парсера.
    Должна включать:
    1. Получение задачи из storage.get_next_task()
    2. Инициализацию браузера/сессии
    3. Сбор данных
    4. Отметку о выполнении storage.mark_task_completed()
    """
    raise NotImplementedError("This is a base template. Use specific collector scripts.")