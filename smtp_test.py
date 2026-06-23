import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

SMTP_SERVER = os.environ.get('MAIL_SERVER')
SMTP_PORT = int(os.environ.get('MAIL_PORT', 465))
USERNAME = os.environ.get('MAIL_USERNAME')
PASSWORD = os.environ.get('MAIL_PASSWORD')
USE_SSL = os.environ.get('MAIL_USE_SSL', 'True') == 'True'

try:
    if USE_SSL:
        server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
    else:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
    server.login(USERNAME, PASSWORD)
    print("✅ SMTP connection successful! Email can be sent.")
    server.quit()
except Exception as e:
    print("❌ SMTP connection failed:", e)
