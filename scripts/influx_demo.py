from influxdb import InfluxDBClient

def _client():
    c = InfluxDBClient(host="localhost", port=8086)
    c.create_database("metrics")
    c.switch_database("metrics")
    return c

def add_cpu(value):
    c = _client()
    c.write_points([{"measurement":"cpu","tags":{"host":"server01"},"fields":{"value": float(value)}}])
    return {"ok": True}

def list_cpu():
    c = _client()
    res = c.query("SELECT value,host,time FROM cpu ORDER BY time DESC LIMIT 5")
    return list(res.get_points())
