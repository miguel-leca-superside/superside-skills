---
name: asana-project-setup
description: Spin up a fully structured Asana project from a creative brief — sections, tasks, owners, and due dates — then post a kickoff summary to Slack. Use when starting a new project, or when someone drops a brief that needs to become an actionable plan across Asana, Notion, and Slack.
---

# Asana Project Setup

Turn a brief into a ready-to-run Asana project so the team starts executing instead of setting up.

## Instructions

1. **Read the brief.** Extract the project name, client, deliverables, key dates, and the responsible lead. If any of these are missing, ask before proceeding.
2. **Choose a template.** Match the work type to one of the standard Superside project shapes: `Design Sprint`, `Video Production`, `Always-On`, or `One-off Asset`.
3. **Create the project** with these sections: `Brief & Assets`, `In Progress`, `Internal Review`, `Client Review`, `Delivered`.
4. **Generate tasks** from the deliverables list. For each deliverable, create a task with an owner, a due date derived from the timeline, and a link back to the brief in Notion.
5. **Post the kickoff** to the project's Slack channel: one message with the project link, the lead, the first milestone, and the three nearest due dates.

## Inputs

- A brief (Notion doc, Google Doc, or pasted text)
- The owning team and project lead
- Target delivery date

## Output

- A structured Asana project URL
- A Slack kickoff message (draft — never posted without confirmation)

## Edge cases

- **No dates in the brief:** propose a timeline working backward from the delivery date and flag it as an assumption.
- **Recurring/always-on work:** create a single rolling section instead of a fixed timeline.
