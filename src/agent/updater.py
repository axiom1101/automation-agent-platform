import time
import os
import shutil
import random
import configparser
import tarfile

config_path = os.getenv('AGENT_CONFIG_PATH', 'configs/settings.ini')
config = configparser.ConfigParser()
config.read(config_path)

DEMO_MODE = config.getboolean('system', 'demo_mode', fallback=True)
CHANNEL = config.get('system', 'channel', fallback='stable')


def sftp_get():
    local_file = 'new_version.txt'
    if DEMO_MODE:
        demo_file = f'demo_cluster/version_{CHANNEL}.txt'
        if os.path.exists(demo_file): shutil.copy(demo_file, local_file)
        return

    import paramiko
    remote_dir = config.get('system', 'sftp_remote_dir', fallback='./updates')
    remote_file = f'{remote_dir}/version_{CHANNEL}.txt'

    private_key_path = config.get('system', 'ssh_key_path', fallback='configs/id_rsa')
    sftp_host = config.get('system', 'sftp_host', fallback='ftp.example.com')
    sftp_user = config.get('system', 'sftp_user', fallback='admin')

    private_key = paramiko.RSAKey.from_private_key_file(private_key_path)
    t = paramiko.Transport((sftp_host, 22))
    t.connect(username=sftp_user, pkey=private_key)

    sftp_f = paramiko.SFTPClient.from_transport(t)
    sftp_f.get(remote_file, local_file)
    t.close()


def update_get():
    local_file_u = 'update.tar.gz'
    if DEMO_MODE:
        demo_file = f'demo_cluster/update_{CHANNEL}.tar.gz'
        if os.path.exists(demo_file): shutil.copy(demo_file, local_file_u)
        return

    import paramiko
    remote_dir = config.get('system', 'sftp_remote_dir', fallback='./updates')
    remote_file_u = f'{remote_dir}/update_{CHANNEL}.tar.gz'

    private_key_path = config.get('system', 'ssh_key_path', fallback='configs/id_rsa')
    sftp_host = config.get('system', 'sftp_host', fallback='ftp.example.com')
    sftp_user = config.get('system', 'sftp_user', fallback='admin')

    private_key = paramiko.RSAKey.from_private_key_file(private_key_path)
    t = paramiko.Transport((sftp_host, 22))
    t.connect(username=sftp_user, pkey=private_key)

    sftp_f = paramiko.SFTPClient.from_transport(t)
    sftp_f.get(remote_file_u, local_file_u)
    t.close()


def run_updater_loop():
    print(f"[UPDATER] Starting OTA polling. Channel: {CHANNEL}, Demo Mode: {DEMO_MODE}")
    while True:
        sftp_get()
        if not os.path.exists('version.txt'):
            with open('version.txt', 'w', encoding='utf-8') as f: f.write("0")

        with open('new_version.txt', 'r', encoding='utf-8') as file:
            new_ver = file.read().strip()
        with open('version.txt', 'r', encoding='utf-8') as file:
            ver = file.read().strip()

        if new_ver > ver:
            print(f"[UPDATER] Update found: {new_ver} > {ver}. Downloading...")
            update_get()

            with open('version.txt', 'w', encoding='utf-8') as file:
                file.write(new_ver)
            break

        time.sleep(random.randint(300, 420))

    if DEMO_MODE:
        print("[DEMO MODE] Update downloaded. Simulating 'sudo reboot'...")
        # В демо-режиме распаковываем прямо тут, чтобы показать процесс
        if os.path.exists('update.tar.gz'):
            with tarfile.open('update.tar.gz', "r:gz") as tar:
                tar.extractall(path=".")
            if os.path.exists('patch_router.py'):
                print("[DEMO MODE] Executing patch_router.py...")
                os.system("python3 patch_router.py")
        print("[DEMO MODE] Updater thread exiting.")
    else:
        print("[SYSTEM] Executing sudo reboot...")
        os.system("sudo reboot")


if __name__ == '__main__':
    run_updater_loop()