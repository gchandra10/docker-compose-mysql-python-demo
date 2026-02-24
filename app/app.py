import os, time
from datetime import datetime
from zoneinfo import ZoneInfo
import mysql.connector
from mysql.connector import Error

LOCAL_TZ = ZoneInfo("America/New_York")   # change if needed

def now_local():
    return datetime.now(tz=ZoneInfo("UTC")).astimezone(LOCAL_TZ)

start_time = now_local()
print(f"=== Container Run Started At: {start_time} ===")

cfg = dict(
    host=os.getenv("DB_HOST","mysql"),
    port=int(os.getenv("DB_PORT","3306")),
    user=os.getenv("DB_USER","remote_user"),
    password=os.getenv("DB_PASSWORD","remote_user-pwd"),
    database=os.getenv("DB_NAME","friends_tv_show"),
)

for attempt in range(60):
    try:
        conn = mysql.connector.connect(**cfg)
        print(f"Connected to DB at: {now_local()}")
        break
    except Error:
        time.sleep(2)
else:
    raise SystemExit("DB never became reachable")

cur = conn.cursor()

query_start = now_local()
print(f"Query Started At: {query_start}")

cur.execute(
    "SELECT character_id, first_name, last_name, occupation "
    "FROM characters ORDER BY character_id"
)

rows = cur.fetchall()

for row in rows:
    print(row)

query_end = now_local()
print(f"Query Finished At: {query_end}")

cur.close()
conn.close()

end_time = now_local()
print(f"=== Container Run Finished At: {end_time} ===")
print(f"Total Execution Time: {(end_time - start_time).total_seconds()} seconds")