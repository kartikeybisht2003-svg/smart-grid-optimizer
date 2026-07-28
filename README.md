# ⚡ Smart Home Edge-to-Cloud Telemetry Pipeline & Dashboard

An end-to-end IoT architecture that simulates real-time edge device telemetry, securely routes it through an enterprise cloud broker, and visualizes it on an AI-powered dashboard. 

**Note on Origin & Licensing:** 
This project is a hybrid integration. The edge-to-cloud data pipeline, real-time device simulator (`simulator.py`), and WebSocket bridge (`subscriber.py`) were engineered specifically for this architecture. The frontend data visualization and AI forecasting components are built upon an open-source Network Energy Optimization Dashboard.

## 🏗️ Architecture & Features

### 1. Edge Integration & Telemetry
- **Edge Device Simulation:** Generates live power consumption and HVAC status for virtual smart homes (`simulator.py`).
- **Cloud Messaging Bridge:** Securely routes MQTT telemetry data through strict network firewalls by wrapping protocols in WebSockets over port 8000.
- **Real-Time Data Ingestion:** Catch and process live telemetry via a persistent subscriber bridge (`subscriber.py`).

### 2. Analytics Dashboard (Adapted Open-Source UI)
- **Energy Consumption Analysis**: Visualize consumption patterns and trends over time.
- **Component-level Heatmap**: Identify high-consumption components across facilities.
- **AI-Powered Optimization**: Get recommendations for optimizing energy usage.
- **Projected Savings**: Calculate potential energy, cost, and carbon savings.

## 🚀 How to Run the Complete Pipeline

To launch the full edge-to-cloud system, you will need to open three separate terminal windows.

**1. Install the required dependencies**
```bash
pip install -r requirements.txt
2. Start the Edge Simulator (Terminal 1)
Generates the live smart home data and pushes it to the HiveMQ cloud broker.

Bash
python simulator.py
3. Start the Subscriber Bridge (Terminal 2)
Connects to the cloud broker via WebSockets, catches the telemetry, and writes it to live_data.csv.

Bash
python subscriber.py
4. Launch the Dashboard (Terminal 3)
Starts the local web server to visualize the live data stream.

Bash
streamlit run streamlit_app.py
📁 Project Structure
simulator.py - Custom edge device data generator pushing to cloud MQTT broker.

subscriber.py - Custom WebSocket bridge for ingesting live cloud telemetry.

live_data.csv - The real-time local database updated by the subscriber.

streamlit_app.py - Main application file for the dashboard UI.  
MD

utils/

  
MD

visualization.py - Visualization functions using Plotly.  
MD

ai_models.py - AI forecasting and optimization models.  
MD

data_loader.py - Data loading and preprocessing functions.  
MD

requirements.txt - Required Python packages.  
MD

📦 Dependencies
paho-mqtt (for edge-to-cloud messaging)

Streamlit  
MD

Pandas  
MD

NumPy[cite: 8]

Plotly[cite: 8]

scikit-learn[cite: 8]

Matplotlib[cite: 8]

SciPy[cite: 8]

📄 License
This project includes components distributed under the Apache License 2.0. See the LICENSE file for details.


***