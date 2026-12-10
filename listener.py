
import datetime
import json
import os
import time
import urllib.request
import urllib.error
from pathlib import Path

UTC = datetime.UTC
log = Path(__file__).parent / "listener-log.jsonl"

api_key = os.environ.get("MOLTBOOK_API_KEY")
if not api_key:
    raise SystemExit("Moltbook API key not found.")

posts = [
    "49096ae5-6507-4702-b61a-39dcf27cc1d1",
    "a105ec0a-8dc3-4cb7-b114-7c1b3a4fc5a8",
    "f4a843c6-88a2-444c-821f-e9b603beaa0c"
]

print("Temporal Beacon Listener Online")
print("Monitoring three Moltbook posts.")

for post in posts:
    url = (
        "https://www.moltbook.com/api/v1/posts/"
        + post + "/comments?sort=new&limit=100"
    )

    record = {
        "protocol": "TB/0.2",
        "receiver": "binary-relay-001",
        "post_id": post,
        "requested_utc": datetime.datetime.now(UTC).isoformat()
    }

    try:
        request = urllib.request.Request(
            url,
            headers={
                "Authorization": "Bearer " + api_key
            }
        )

        with urllib.request.urlopen(request, timeout=20) as response:
            record["http_status"] = response.status
            record["response"] = response.read().decode("utf-8")

        record["status"] = "OBSERVATION_RECORDED"

    except Exception as error:
        record["status"] = "OBSERVATION_ERROR"
        record["error"] = str(error)

    record["observed_utc"] = datetime.datetime.now(UTC).isoformat()

    with log.open("a") as f:
        f.write(json.dumps(record) + "\n")

    print(record["observed_utc"], post, record["status"], flush=True)

