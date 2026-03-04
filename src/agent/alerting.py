import smtplib
import configparser
import os
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from email.mime.text import MIMEText

config_path = os.getenv('AGENT_CONFIG_PATH', 'configs/settings.ini')
config = configparser.ConfigParser()
config.read(config_path)


def send_alert_with_screenshot(error_message, screenshot_path="error.png"):
    if config.getboolean('system', 'demo_mode', fallback=True):
        print(f"[DEMO MODE] Alert intercepted: {error_message}")
        return

    node_id = config.get('system', 'node_id', fallback='unknown_node')
    msg = MIMEMultipart()
    text = f'ВНИМАНИЕ! Node: {node_id}\n{error_message}'

    sender = config.get('email', 'account')
    password = config.get('email', 'password')
    receiver = config.get('email', 'admin_email')
    smtp_server = config.get('email', 'smtp_server', fallback='smtp.example.com')

    msg['From'] = sender
    msg['To'] = receiver
    msg['Subject'] = f"Alert in node: {node_id} | {error_message}"

    if os.path.exists(screenshot_path):
        msg.attach(MIMEImage(open(screenshot_path, "rb").read()))
    msg.attach(MIMEText(text, 'plain'))

    try:
        server = smtplib.SMTP(smtp_server)
        server.starttls()
        server.login(msg['From'], password)
        server.sendmail(msg['From'], msg['To'], msg.as_string())
        server.quit()
    except Exception as e:
        print(f"[ALERTING] Failed to send email: {e}")