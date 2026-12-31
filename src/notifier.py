import os
import requests

def send_notificiations(title, message, url=None):
    topic = os.environ["NTFY_TOPIC"]
    safe_title = title.encode("latin-1", "ignore").decode("latin-1")
    headers = {"Title": safe_title}
    if url:
        headers["Click"] = url
    resp = requests.post(
        f"https://ntfy.sh/{topic}",
        data=message.encode("utf-8"),
        headers=headers,
        timeout=10,
    )
    resp.raise_for_status()