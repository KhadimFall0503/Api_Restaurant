from django.core.mail import send_mail
from twilio.rest import Client
import os

def send_email_notification(subject, message, recipient):
    send_mail(
        subject,
        message,
        "noreply@restaurant.com",
        [recipient],
        fail_silently=False,
    )

def send_sms_notification(to, message):
    client = Client(os.getenv("TWILIO_SID"), os.getenv("TWILIO_AUTH"))
    client.messages.create(
        body=message,
        from_=os.getenv("TWILIO_PHONE"),
        to=to
    )
