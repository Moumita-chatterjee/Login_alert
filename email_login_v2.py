"""
Objective: Email login alert
Name: Moumita Chatterjee
Date: 06-11-2025
"""
import smtplib
from email.message import EmailMessage
from pathlib import Path
from datetime import datetime
import os
import sys


def details():
    sender_email = os.environ.get("SENDER_EMAIL","moumitachatterjeesm@gmail.com")
    receiver_email = os.environ.get("RECEIVER_EMAIL", "moumitachatterjeesm@gmail.com")
    app_password = os.environ.get("APP_PASSWORD" )
    return sender_email,receiver_email,app_password


def log_time():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        current_user = os.getlogin()
    except Exception:
        current_user = "Unknown"
    return f"Login time: {current_time}\nUser: {current_user}"


if __name__ == "__main__":
    sender_email,receiver_email,app_password = details()
    log_info = log_time()

    #Create email
    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = "Test mail with attachment"
    msg.set_content(f"This is a test email with an attachment.\n\n{log_info}")

    #SMTP session
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)

    #log_time()

    print("✅ Email sent with login information!")