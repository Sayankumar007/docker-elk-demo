import time
import logging
import datetime
from elasticsearch import Elasticsearch

# Disable logs temporarily
logging.disable(logging.CRITICAL)

def connect():
    while True:
        try:
            es = Elasticsearch(["http://elasticsearch:9200"], request_timeout=5)
            es.info()
            return es
        except Exception:
            time.sleep(2)

es = connect()

# Enable logging
logging.disable(logging.NOTSET)
logging.basicConfig(level=logging.INFO, format="%(message)s")
logging.info("Connected to Elasticsearch")

# We are using timezone-aware timestamps (UTC) to ensure consistency 
# across distributed systems and avoid ambiguity in log analysis.
while True:
    data = {
        "event": "system_heart_beat",
        "status": "working",
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "source": "app1_system"
    }

    try:
        r = es.index(index="mtech-logs", document=data)
        logging.info(f"[APP1] Sent: {data} → ID: {r['_id']}")
    except Exception:
        logging.warning("[APP1] Reconnecting to Elasticsearch...")
        es = connect()

    time.sleep(30)