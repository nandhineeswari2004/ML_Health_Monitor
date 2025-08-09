# sms_alert.py
from twilio.rest import Client

def send_sms_alert(to_number, message_body, account_sid, auth_token, from_number):
    try:
        client = Client(account_sid, auth_token)
        message = client.messages.create(
            to=to_number,
            from_=from_number,
            body=message_body
        )
        print("✅ SMS sent")
        return True
    except Exception as e:
        print(f"❌ SMS failed: {e}")
        return False
