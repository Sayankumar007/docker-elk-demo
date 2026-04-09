from flask import Flask
import json
import socket
import datetime
import time

app = Flask(__name__)

def send_log(data):
    for _ in range(3):  # retry mechanism
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect(("logstash", 5000))
            s.send((json.dumps(data) + "\n").encode())
            s.close()
            return
        except Exception as e:
            print("Logstash not ready, retrying...", e)
            time.sleep(1)

@app.route('/')
def home():
    log = {
        "event": "home_access",
        "status": "success",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source": "app2_flask"
    }
    send_log(log)
    return "Hello ELK!"

@app.route('/error')
def error():
    log = {
        "event": "error_event",
        "status": "failed",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source": "app2_flask"
    }
    send_log(log)
    return "Error route triggered!"

@app.route('/warning')
def warning():
    log = {
        "event": "suspicious_event",
        "status": "warning",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source": "app2_flask"
    }
    send_log(log)
    return "Warning triggered!"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
    
    
    
# Flask App (app2.py)
#    ↓ (TCP JSON)
# Logstash (input → filter → output)
#    ↓
# Elasticsearch (index = mtech-logs)