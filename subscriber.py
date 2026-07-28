import paho.mqtt.client as mqtt
import json
import pandas as pd
import os

# Configuration - Cloud WebSockets
BROKER = "broker.hivemq.com"
PORT = 8000
TOPIC = "my_custom_smartgrid_123/power_usage"
DATA_FILE = "live_data.csv"

# Initialize an empty CSV file with headers if it doesn't exist yet
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["timestamp", "house_id", "current_power_kw", "hvac_status"])
    df.to_csv(DATA_FILE, index=False)

def on_connect(client, userdata, flags, rc):
    print("Bridge connected to Cloud Broker via WebSockets! Listening for data...")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())
    print(f"Caught data: {payload}")
    
    df = pd.read_csv(DATA_FILE)
    new_row = pd.DataFrame([payload])
    df = pd.concat([df, new_row], ignore_index=True)
    df = df.tail(100) 
    df.to_csv(DATA_FILE, index=False)

# Initialize with transport="websockets" to punch through firewalls
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, transport="websockets")
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_forever()