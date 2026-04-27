from flask import Flask, jsonify, send_file
from flask import render_template
import serial
import threading

# 🔌 CHANGE PORT
ser = serial.Serial('COM15', 115200, timeout=1)

app = Flask(__name__)

# Shared data
data = {
    "own_lat": 0.0,
    "own_lon": 0.0,
    "lora_lat": 0.0,
    "lora_lon": 0.0,
    "rssi": 0
}

# 📡 Serial thread
def read_serial():
    while True:
        try:
            line = ser.readline().decode('utf-8', errors='ignore').strip()
            print("RAW:", line)
            # 🔍 Only process clean DATA line
            if "DATA," in line:
                line = line[line.index("DATA,"):]   # extract clean part

                print("CLEAN:", line)

                parts = line.split(",")

                if len(parts) >= 6:
                    data["own_lat"] = float(parts[1])
                    data["own_lon"] = float(parts[2])
                    data["lora_lat"] = float(parts[3])
                    data["lora_lon"] = float(parts[4])
                    data["rssi"] = int(parts[5])

                    print("✅ UPDATED:", data)

        except Exception as e:
            print("Error:", e)
# 🌐 Serve HTML
@app.route('/')
def home():
    

    return render_template("map.html")

# 📡 API endpoint
@app.route('/data')
def get_data():
    return jsonify(data)

if __name__ == '__main__':
    t = threading.Thread(target=read_serial)
    t.daemon = True
    t.start()

    app.run(port=5000, debug=True, use_reloader=False)