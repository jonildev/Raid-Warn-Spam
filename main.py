import requests
import sys

# Your webhook URL (use one from YOUR server only!)
WEBHOOK_URL = "https://discord.com/api/webhooks/1397596285497901252/NQScUmuRZX2hnNbJQByPNkX3TWiabcqAv-el4LnKNsnxVvVsYqUM_A5tjYmf3XJs_m6E"

# Role ID of the role you want to ping
ROLE_ID = "1404381547221614703"  # replace with your role ID

# Alert message
server_info = input("What server is being raided? \n")
ALERT_MESSAGE = f"<@&{ROLE_ID}> 🚨 RAID ALERT! Server: {server_info} 🚨"

def send_alert():
    data = {"content": ALERT_MESSAGE}
    response = requests.post(WEBHOOK_URL, json=data)
    if response.status_code == 204:
        print("Alert sent!")
    else:
        print(f"Failed to send alert: {response.status_code} {response.text}")

while True:
    send_alert()

print("Alert cycle complete.")