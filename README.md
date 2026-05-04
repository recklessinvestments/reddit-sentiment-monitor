# Reddit Sentiment Monitor

A personal-use, read-only tool for monitoring discussion trends in public finance and investing subreddits.

## Status

Early development. Awaiting Reddit Data API access approval.

## Overview

This is a private, single-user Python script designed to run on a home server (Mac Mini). It periodically polls a small list of public subreddits, stores new posts and comments in a local SQLite database, runs lightweight offline analytics (keyword frequency, ticker mention counts, post velocity), and sends private email alerts when noteworthy patterns appear.

The tool is for personal research only. It does not post, comment, vote, message, or interact with any Reddit user or content in any way.

## Architecture

- **Language:** Python 3
- **Reddit client:** [PRAW](https://praw.readthedocs.io/) (Python Reddit API Wrapper)
- **Storage:** SQLite (local file)
- **Scheduler:** Standard cron / launchd
- **Output:** Local dashboard (private, home network only) and email alerts to the developer

## Planned subreddits

A small set of public finance and investing communities, e.g. r/investing, r/stocks, r/AusFinance, r/ASX.

## API usage profile

- Read-only access to public posts and comments
- OAuth2 via script-type app, single user (the developer)
- Estimated peak volume: well below 60 requests/minute
- Typical steady-state: 5–15 requests/minute
- Respects all rate-limit headers with exponential backoff
- Unique, descriptive User-Agent in Reddit's recommended format

## What this app does NOT do

- No posting, commenting, voting, saving, hiding, reporting, messaging, or chat
- No access to private messages, modmail, or non-public content
- No moderation actions
- No scraping of user profiles
- No redistribution, resale, or republication of Reddit content
- No use of Reddit data for AI/ML training
- No bypassing of rate limits, NSFW gates, or geographic restrictions

## Compliance

The project is built to comply with Reddit's [Data API Terms](https://www.redditinc.com/policies/data-api-terms) and [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564). Deleted content is purged from local storage on next sync.

## License

Private project. Not licensed for redistribution.
