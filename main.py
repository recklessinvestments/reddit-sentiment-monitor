"""
Reddit Sentiment Monitor
A personal-use, read-only tool for monitoring discussion trends in
public finance and investing subreddits.

Status: skeleton / early development.
Awaiting Reddit Data API access approval before active development begins.
"""

import os
from dotenv import load_dotenv

# Credentials are loaded from a local .env file, never committed to git.
load_dotenv()

REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USERNAME = os.getenv("REDDIT_USERNAME")
REDDIT_PASSWORD = os.getenv("REDDIT_PASSWORD")
USER_AGENT = f"macos:reddit-sentiment-monitor:v0.1 (by /u/{REDDIT_USERNAME})"

# Subreddits to monitor (placeholder list)
SUBREDDITS = [
    "investing",
    "stocks",
    "AusFinance",
    "ASX",
]


def authenticate():
    """Authenticate with Reddit using PRAW (script-type OAuth)."""
    # import praw
    # return praw.Reddit(
    #     client_id=REDDIT_CLIENT_ID,
    #     client_secret=REDDIT_CLIENT_SECRET,
    #     username=REDDIT_USERNAME,
    #     password=REDDIT_PASSWORD,
    #     user_agent=USER_AGENT,
    # )
    pass


def fetch_new_posts(reddit, subreddit_name, limit=50):
    """Fetch new posts from a single subreddit, read-only."""
    pass


def store_posts(posts):
    """Persist fetched posts to local SQLite database."""
    pass


def purge_deleted():
    """Remove locally-stored items that have been deleted on Reddit."""
    pass


def analyse():
    """Run offline analytics on the local database (keyword and ticker counts, velocity)."""
    pass


def send_alerts(findings):
    """Email private alerts to the developer when noteworthy patterns appear."""
    pass


def main():
    """Single polling cycle. Intended to be run on a schedule (cron / launchd)."""
    reddit = authenticate()
    for sub in SUBREDDITS:
        posts = fetch_new_posts(reddit, sub)
        store_posts(posts)
    purge_deleted()
    findings = analyse()
    if findings:
        send_alerts(findings)


if __name__ == "__main__":
    main()
