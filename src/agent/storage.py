import os
import configparser
import sqlite3

try:
    import pymysql
except ImportError:
    pymysql = None

config_path = os.getenv('AGENT_CONFIG_PATH', 'configs/settings.ini')
config = configparser.ConfigParser()
config.read(config_path)

DEMO_MODE = config.getboolean('system', 'demo_mode', fallback=True)
NODE_ID = config.get('system', 'node_id', fallback='demo_node_01')

def connect_bd():
    if DEMO_MODE:
        db_path = 'demo_cluster/demo.db'
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        _init_demo_db(conn)
        return conn
    else:
        if pymysql is None: return None
        host = config.get('database', 'host', fallback='localhost')
        user = config.get('database', 'user', fallback='root')
        password = config.get('database', 'password', fallback='')
        db_name = config.get('database', 'db_name', fallback='parser_db')
        try:
            return pymysql.connect(host=host, port=3306, user=user, password=password, database=db_name, cursorclass=pymysql.cursors.DictCursor)
        except Exception as ex:
            print(f"[STORAGE] Connection error: {ex}")
            return None

def _init_demo_db(conn):
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, url TEXT, status TEXT DEFAULT 'pending', assigned_node TEXT)''')
    cursor.execute("SELECT COUNT(*) FROM tasks")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO tasks (url) VALUES ('https://quotes.toscrape.com/page/1/')")
        conn.commit()

def get_next_task():
    connection = connect_bd()
    if not connection: return None
    task = None
    try:
        if DEMO_MODE:
            cursor = connection.cursor()
            cursor.execute("BEGIN EXCLUSIVE")
            cursor.execute("SELECT id, url FROM tasks WHERE status = 'pending' LIMIT 1")
            row = cursor.fetchone()
            if row:
                task = dict(row)
                cursor.execute("UPDATE tasks SET status = 'processing', assigned_node = ? WHERE id = ?", (NODE_ID, task['id']))
            connection.commit()
        else:
            with connection.cursor() as cursor:
                cursor.execute("SELECT id, url FROM tasks WHERE status = 'pending' LIMIT 1 FOR UPDATE")
                row = cursor.fetchone()
                if row:
                    task = row
                    cursor.execute(f"UPDATE tasks SET status = 'processing', assigned_node = '{NODE_ID}' WHERE id = {task['id']}")
            connection.commit()
    except Exception as e:
        print(f"[STORAGE] Error: {e}")
    finally:
        connection.close()
    return task

def mark_task_completed(task_id):
    connection = connect_bd()
    if not connection: return
    try:
        cursor = connection.cursor()
        if DEMO_MODE:
            cursor.execute("UPDATE tasks SET status = 'completed' WHERE id = ?", (task_id,))
        else:
            with connection.cursor() as cursor:
                cursor.execute(f"UPDATE tasks SET status = 'completed' WHERE id = {task_id}")
        connection.commit()
    finally:
        connection.close()