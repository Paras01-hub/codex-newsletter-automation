# Beginner's guide

## The parts

The workflow describes what should happen. The agent coordinates the steps. Tools perform specific operations. This is the Workflows, Agent and Tools (WAT) pattern.

JSON stores content in named fields. HTML describes how the newsletter appears. EML packages plain text, HTML and artwork into an email file.

## Your first run

Run the command in the README. Python reads examples/brief.json and examples/artwork.jpg and creates a new output folder. Open newsletter.html to inspect the result.

Edit the title, introduction, sections or takeaway in your own brief. Each section includes a source name and URL. Rendering verifies required fields and URL structure. A person or agent must still verify the claims and source quality.

## Research and artwork

An active Codex session uses available search and image tools. Save a new brief and image for each edition. Specify the audience and desired takeaway so the newsletter solves a concrete reader need.

## Email delivery

The renderer builds an EML with an inline image and plain-text alternative. The Gmail connector can create an HTML draft with a corresponding Content-ID image. Opening local HTML alone does not send email. Check the Gmail draft on desktop and mobile before sending.

## Reuse

The skill contains instructions and a renderer. Installing it makes the process available to future Codex sessions. It still depends on the agent's available research, graphics and Gmail tools.

## GitHub

A repository stores files. A commit records a version. Publishing makes the chosen files accessible to others. Public source control does not schedule or host the full workflow.

## Deployment path

Select a runtime and scheduler. Implement supported research, writing, image and email integrations. Store credentials privately, add logs, cap retries and prevent duplicate sends. Start with draft creation and verify behavior before unattended delivery. The current project has not completed those deployment steps.

## Review quality

Check factual claims, source links, reader usefulness, mobile layout and image relevance. Measure actual reader feedback before making performance claims.
