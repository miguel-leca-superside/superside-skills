---
name: daily-task-briefing
description: Set up an automated daily morning briefing for Superside creatives that reads milestone and task updates from the "Phases and Tasks" Slack bot and delivers a digest to Slack each morning. Use this skill whenever a Superside creative wants to automate their daily task reminder, get a morning summary of their project milestones, set up a briefing from Phases and Tasks, or stop manually checking what's due each day. Trigger even if they just say "I want a daily reminder of my tasks" or "set up my morning briefing."
---

# Daily Task Briefing — Superside Creatives

This skill sets up an automated daily digest for Superside creatives. Each morning it pulls your latest milestones and deadlines from the Phases and Tasks Slack bot and sends a clean briefing straight to your Slack — so you always know what's due without manually checking.

## Step 1: Check Slack is connected

Check whether the Slack MCP connector is available in the current session. If it's not connected, show the user a connector suggestion for Slack and wait for them to connect before continuing.

## Step 2: Find the user's Phases and Tasks DM

Use `slack_search_public_and_private` to find the user's DM with the Phases and Tasks bot:
- Query: `"phases tasks"`
- channel_types: `"im"`
- include_bots: `true`
- sort: `"timestamp"`

From the results, extract:
- **DM channel ID** — the channel ID starting with `D` (e.g. `D09RMLF0LM9`)
- **User's own Slack user ID** — starting with `U`, found in the participants list

If no results come back, ask the user to confirm they receive DMs from a bot called "Phases and Tasks" in their workspace. They may need to check Slack directly and find any message from it.

## Step 3: Ask for timing and timezone

Ask the user two quick questions:
1. What time each morning they'd like the briefing (e.g. 9 AM, 10 AM)
2. Their timezone (e.g. Argentina/Buenos Aires, UTC-3, CET, EST)

## Step 4: Create the scheduled task

Create a scheduled task using the template below. Before creating it, substitute:
- `[DM_CHANNEL_ID]` → the channel ID found in Step 2
- `[TIMEZONE]` → the user's timezone from Step 3

Set the cron expression to match the user's chosen time in their local timezone (cron runs in local time, so use the hour directly — e.g. 9 AM = `0 9 * * *`).

### Scheduled task prompt template

```
Search the Slack DM channel [DM_CHANNEL_ID] (the "Phases and Tasks" bot) for messages from the last 7 days using the Slack connector. Look for milestone assignments, task updates, and upcoming deadlines.

Compile a daily digest with:
- Tasks/milestones due today (flag anything due today or already overdue)
- Upcoming this week (due in the next 7 days), grouped by project
- Any recent task updates (deadline changes, new assignments)

Then send the digest as a Slack DM to the Slackbot channel (channel ID: USLACKBOT) using slack_send_message.

Format the message in Slack markdown (*bold*, bullet points, no # headers):

*☀️ Good morning! Here's your task briefing for [Day, Date].*

*🔴 Due Today*
• *Project Name* (Client) — Task name, due at HH:MM PM

*🟡 Due Tomorrow*
• *Project Name* (Client) — Task name, due at HH:MM PM

*📅 Later This Week*
• *Project Name* (Client) — Task name, Day Date at HH:MM PM

Skip any section with no items. If nothing is due this week, say so briefly. Show all times in [TIMEZONE].
```

## Step 5: Confirm and offer a test run

After creating the task, let the user know it's set up and briefly explain:
- It runs automatically every morning at their chosen time
- The app needs to be open for it to run — if closed, it fires on next launch
- They can manage or pause it from the Scheduled section in the sidebar

Offer to send a test digest right now so they can see it in Slack before tomorrow. If they say yes, run the digest immediately using the same steps as the scheduled task prompt (search the DM, compile the briefing, send to USLACKBOT).
