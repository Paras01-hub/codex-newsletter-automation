# Codex Newsletter Automation

A reusable newsletter workflow built with ChatGPT Desktop, Codex, Python and Gmail.

Given a topic, an active agent researches sources, writes the content, generates artwork and prepares a branded newsletter for review. The Python renderer creates portable HTML and a MIME email with an inline image.

![Sample newsletter artwork](examples/artwork.jpg)

## What works

- Reusable Codex skill with research and review instructions.
- JSON content separated from HTML formatting.
- Input validation and HTTP(S) source links.
- PNG and JPEG inline email images.
- Portable preview folders containing their artwork.
- Plain-text email alternative.
- Existing editions protected from accidental overwrite.
- Gmail drafts through the active agent's connected Gmail tools.

## Run the local example

Python 3.10 or later is sufficient. No third-party Python packages or API keys are required for local rendering.

```sh
git clone https://github.com/Paras01-hub/codex-newsletter-automation.git
cd codex-newsletter-automation
python tools/render_html.py --brief examples/brief.json --image examples/artwork.jpg --output outputs/my-first-edition
```

Open outputs/my-first-edition/newsletter.html in your browser. The EML file contains the formatted email and inline artwork. Choose a new output folder for each edition.

## Use the skill

Copy skills/newsletter-automation into your Codex skills directory, then ask:

> Use $newsletter-automation to create a newsletter about AI automation for small businesses. Research primary sources, generate matching artwork and prepare a Gmail draft for review.

Search, image generation and Gmail capabilities depend on the tools connected to your active agent. Local rendering works independently.

## Architecture

1. Workflow instructions define the outcome and checks.
2. The agent researches, writes and coordinates tools.
3. Python converts the reviewed brief and artwork into HTML and email.
4. The Gmail connector creates a draft when requested.
5. A person reviews the result before authorized sending.

## Current scope

This is a personal learning and portfolio project inspired by Nate Herk's Day 1 AIS challenge and WAT framework, adapted to Codex. Research, artwork and Gmail drafting require an active agent session. No unattended deployment is configured. Inbox delivery was tested during the original build. Cross-client appearance still requires testing.

## Publishing and deployment

GitHub stores the code and version history. To run on a schedule, implement integrations supported by your hosted runtime, configure credentials, scheduling, logging, retry limits and duplicate-send prevention. ChatGPT subscription tools do not automatically become hosted API integrations.

Use fictional sample data in public commits. Keep credentials, OAuth tokens, customer data, email exports and private operational documents outside the repository.

See [the learning guide](docs/learning-guide.md) and [workflow](workflows/newsletter.md).
