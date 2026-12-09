# import os

# from dotenv import load_dotenv
# from twilio.rest import Client

# load_dotenv()


# # ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
# # AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
# # TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
# TWILIO_ACCOUNT_SID="AC5b80aaefeb8e33ab4e5d00fe16cb95ee"
# TWILIO_AUTH_TOKEN="0c37250e2840847089aedafca440b5c9"
# TWILIO_PHONE_NUMBER=+918074706033


# client = Client(
#     TWILIO_ACCOUNT_SID,
#     TWILIO_AUTH_TOKEN
# )


# def send_sms(phone_number, message_body):

#     message = client.messages.create(
#         body=message_body,
#         from_=TWILIO_PHONE_NUMBER,
#         to=phone_number
#     )

#     return {
#         "sid": message.sid,
#         "status": message.status
#     }

# send_sms("+918897422051", "Hello from Twilio!")


# Download the helper library from https://www.twilio.com/docs/python/install
import os
from twilio.rest import Client

# Find your Account SID and Auth Token at twilio.com/console
# and set the environment variables. See http://twil.io/secure
account_sid = "AC5b80aaefeb8e33ab4e5d00fe16cb95ee"
auth_token = "0c37250e2840847089aedafca440b5c9"
client = Client(account_sid, auth_token)

verification = client.verify.v2.services(
    "VAaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
).verifications.create(to="+918897422051", channel="sms")

print(verification.sid)