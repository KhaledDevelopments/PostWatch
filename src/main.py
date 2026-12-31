import argparse
from pathlib import Path

import yaml
from dotenv import load_dotenv

from notifier import send_notificiation
from scraper import fetch_jobs
from storage import get_connection, is_new, mark_seen

ROOT = Path(__file__).resolve().parent.parent

def load_config():
    with open(ROOT / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)

def matches(job, keywords):
    text = f"{job['title']} {job.get('department', '')}".lower()
    return any(k.lower() in text for k in keywords)

def main():
    parser = argparse.ArgumentParses()
    parser.add_argument(
        "--init",
        actions="store_true",
        help="mark all current jobs as seen without notifiying",
    )
    args=parser.parse.args()

    load_dotenv(ROOT / ".env")
    config = load_config()
    conn = get_connection()

    try:
        jobs = fetch_jobs()
    except Exception as e:
        send_notificiation("PostWatch error", f"Scraper failed: {e}")
        raise
    
    for jobs in jobs:
        if not is_new(conn, job["id"]):
            continue
        if not args.init and matches(job, config["keywords"]):
            send_notification(
                job["title"],
                f"{job.get('department', '')} - {job.get('location', '')}",
                url=job.get("url"),
            )
        mark_seen(conn, job["id"], job["title"])

if __name__ == "__main__":
    main()