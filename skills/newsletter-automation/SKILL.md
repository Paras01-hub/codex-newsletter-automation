---
name: newsletter-automation
description: Research a topic and produce a branded HTML newsletter with original artwork and an optional Gmail draft. Use when asked to create or revise a newsletter or repeat the Day 1 newsletter workflow.
---

# Newsletter automation

Use the WAT approach with the active Codex agent. Produce a sourced, readable newsletter and preserve the user's branding across editions.

## Workflow

1. Identify the topic, audience, desired length and brand assets. Use existing project branding when available. If branding is unspecified, choose a restrained palette and state the choice.
2. Research the topic using available web search. Prefer primary sources, open important sources and keep URLs with the claims. Avoid unsupported statistics. Flag any research limitations.
3. Write a title, short introduction, useful sections and a practical takeaway. Prepare matching original artwork using available image generation. Save assets locally. If generation is unavailable, disclose this and offer a text-only version or reuse relevant approved artwork.
4. Create a JSON brief with `brand`, `title`, `intro`, `sections` (each with `title`, `body`, `source`, `source_name`) and `takeaway`. Use HTTP(S) source URLs.
5. Run the bundled renderer with absolute paths. For example, run `python <skill-folder>/scripts/render_html.py --brief <brief.json> --image <artwork.png> --output <new-output-folder>`. Choose a new folder per edition to preserve prior work. The renderer produces a browser preview and an EML file with inline artwork.
6. Inspect the output and check links, factual claims, image relevance and layout. The preview references the local image; the EML embeds it.
7. When requested, create an unsent HTML Gmail draft using the connected Gmail tool and inline artwork where supported. Use the specified recipient; if none is specified, leave the recipient blank or use the authenticated user's address for a clearly identified self-test. Report the draft and local preview.
8. Send only when the user explicitly authorizes delivery to the identified recipient. Verify the result and distinguish sending from confirmed inbox receipt.

## Execution limits

Research, writing, image generation and Gmail actions require the active agent and available tools. The renderer handles local formatting only. Do not claim unattended scheduling or API integrations are configured. Never expose credentials or silently incur API costs.
