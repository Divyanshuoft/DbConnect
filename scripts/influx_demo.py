# scripts/influx_demo.py
import os, time
from dotenv import load_dotenv
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS

load_dotenv(dotenv_path=".env")

URL    = os.environ["INFLUXDB_URL"]
ORG    = os.environ["INFLUXDB_ORG"]
BUCKET = os.environ["INFLUXDB_BUCKET"]
TOKEN  = os.environ["INFLUXDB_TOKEN"]

_client = InfluxDBClient(url=URL, token=TOKEN, org=ORG, timeout=10_000)
_write  = _client.write_api(write_options=SYNCHRONOUS)
_query  = _client.query_api()

def add_cpu(value: float, host: str = "server01"):
    p = (
        Point("cpu")
        .tag("host", host)
        .field("usage", float(value))
        .time(time.time_ns(), WritePrecision.NS)
    )
    _write.write(bucket=BUCKET, org=ORG, record=p)
    return {"ok": True, "measurement": "cpu", "host": host, "usage": float(value)}

def list_cpu(limit: int = 10):
    flux = f'''
      from(bucket:"{BUCKET}")
        |> range(start: -1h)
        |> filter(fn: (r) => r._measurement == "cpu")
        |> sort(columns: ["_time"], desc: true)
        |> limit(n:{limit})
    '''
    tables = _query.query(flux, org=ORG)
    rows = []
    for t in tables:
        for r in t.records:
            rows.append({
                "time": r.get_time().isoformat(),
                "host": r.values.get("host"),
                "field": r.get_field(),
                "value": r.get_value(),
            })
    return rows

def health():
    h = _client.health()
    return {"status": h.status}
