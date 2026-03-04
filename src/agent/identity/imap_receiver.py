import imaplib
import email
import time
import configparser
import os

config_path = os.getenv('AGENT_CONFIG_PATH', 'configs/settings.ini')
config = configparser.ConfigParser()
config.read(config_path)


def get_verification_code(target_sender="Target_Platform", folder="inbox"):
    if config.getboolean('system', 'demo_mode', fallback=True):
        return "DEMO_CONFIRMATION_CODE_12345"

    account = config.get('email', 'account')
    password = config.get('email', 'password')
    imap_server = config.get('email', 'imap_server', fallback='imap.example.com')

    try:
        mail = imaplib.IMAP4_SSL(imap_server)
        mail.login(account, password)
        mail.select(folder)

        while True:
            result, data = mail.search(None, f'(FROM "{target_sender}")')
            ids = data[0].split()

            if not ids:
                time.sleep(3)
            else:
                latest_email_id = ids[-1]
                result, data = mail.fetch(latest_email_id, "(RFC822)")

                raw_email_string = data[0][1].decode('utf-8')
                email_message = email.message_from_string(raw_email_string)

                if email_message.is_multipart():
                    for payload in email_message.get_payload():
                        body = payload.get_payload(decode=False)
                        print(f"[IMAP] Parsed multipart message. Body length: {len(body)} chars.")
                        return "EXTRACTED_CODE_OR_LINK"
                else:
                    body = email_message.get_payload(decode=False)
                    print(f"[IMAP] Parsed single message. Body length: {len(body)} chars.")
                    return "EXTRACTED_CODE_OR_LINK"
    except Exception as e:
        print(f"[IMAP] Error: {e}")
        return None