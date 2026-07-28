import paho.mqtt.client as mqtt
import time
import json
import random
from datetime import datetime

# Cloud Configuration - Cloud WebSockets
BROKER = "broker.hivemq.com"
PORT = 8000
TOPIC = "my_custom_smartgrid_123/power_usage"

# Initialize with transport="websockets" to punch through firewalls
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, transport="websockets")
print(f"Connecting to cloud broker at {BROKER} on port {PORT}...")
client.connect(BROKER, PORT, 60)

print("Simulator started! Generating smart home data...")

# The virtual houses we are monitoring
house_ids = ["House_A", "House_B", "House_C", "House_D"]

try:
    while True:
        for house in house_ids:
            # Generate fake power telemetry
            payload = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "house_id": house,
                "current_power_kw": round(random.uniform(0.5, 4.2), 2),
                "hvac_status": random.choice(["ON", "OFF"])
            }
            
            # Publish to the cloud
            client.publish(TOPIC, json.dumps(payload))
            print(f"Sent: {payload}")
            time.sleep(0.5) 
            
        time.sleep(2) 
        
except KeyboardInterrupt:
    print("\nSimulator stopped.")