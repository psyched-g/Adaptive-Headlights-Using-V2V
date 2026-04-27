# Adaptive Headlight System with V2V LoRa RSSI and GOS Dashboard

This project implements a simple adaptive headlight support system using vehicle-to-vehicle (V2V) communication over LoRa. It reads GPS and RSSI data from a LoRa-connected device, then displays live vehicle positions and signal strength on a browser-based dashboard.

## Features

- Receives data from a serial LoRa receiver
- Parses V2V data including own-vehicle GPS, remote vehicle GPS, and RSSI
- Serves a live map dashboard using Leaflet
- Updates a GOS-style dashboard panel with current RSSI and location values
- Visualizes own vehicle, remote vehicle, and the connection line between them

## How it works

1. `gps-tracker/server.py` opens a serial port to read incoming data from the LoRa module.
2. It expects lines containing `DATA,<own_lat>,<own_lon>,<lora_lat>,<lora_lon>,<rssi>`.
3. The Flask server exposes an API endpoint at `/data` that returns the latest parsed values as JSON.
4. The dashboard page at `/` loads `gps-tracker/templates/map.html` and polls `/data` every second.
5. The dashboard updates map markers, the connecting line, and RSSI display in real time.

## Requirements

- Python 3.x
- `Flask`
- `pyserial`

## Installation

1. Activate the Python virtual environment:

```powershell
cd "c:\Users\gauth\OneDrive\Documents\WORK\MTech\SEM 2\AUTOMOTIVE\project_auto"
.\env\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r gps-tracker/requirements.txt
```

## Configuration

- Open `gps-tracker/server.py`.
- Update the serial port path at the top of the file:

```python
ser = serial.Serial('COM15', 115200, timeout=1)
```

- Make sure the LoRa receiver is connected and using the same COM port and baud rate.

## Run the server

```powershell
python gps-tracker/server.py
```

Then open the dashboard in your browser:

```text
http://127.0.0.1:5000/
```

## Data format

The application expects each serial data line to include the following comma-separated values:

- `DATA`
- own vehicle latitude
- own vehicle longitude
- remote (LoRa) vehicle latitude
- remote (LoRa) vehicle longitude
- RSSI value

Example:

```text
DATA,12.9716,77.5946,12.9720,77.5930,-78
```

## File structure

- `gps-tracker/server.py` - Flask server and serial reader
- `gps-tracker/templates/map.html` - browser dashboard using Leaflet
- `gps-tracker/requirements.txt` - Python dependency list

## Notes

- The dashboard uses OpenStreetMap tiles and updates every second.
- The app is designed as a proof-of-concept for V2V-aware adaptive headlight systems with a live governor/driver information dashboard.
- If you want a custom dashboard layout, you can update `gps-tracker/templates/map.html`.
