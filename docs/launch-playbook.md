# Launch playbook for the first 100 stars

This project is designed to be small enough to understand in 30 seconds and useful enough to try immediately.

## Positioning

One sentence:

> ctxpack turns any repo into a clean, token-aware context file for AI coding tools - locally, safely, with no API key.

Avoid positioning it as an "AI agent". It is more credible as a small, boring, reliable helper.

## Launch checklist

Before posting:

- Confirm GitHub links in README and `pyproject.toml`.
- Add 2 screenshots or terminal recordings.
- Create three GitHub issues labeled `good first issue`.
- Tag release `v0.1.0`.
- Test installation from a clean virtual environment.
- Pin a launch tweet/post with the one-command demo.

## Where to post

- Hacker News: `Show HN: ctxpack - Pack a repo into LLM-ready context locally`
- Reddit: r/LocalLLaMA, r/Python, r/commandline, r/ClaudeAI, r/ChatGPTCoding
- X/Twitter: short demo GIF + before/after prompt
- LinkedIn: angle it as a practical AI coding workflow tool
- Product Hunt: only after you have screenshots, examples, and first user feedback

## First comment template for Hacker News

I built this because I kept manually copying repo files into AI coding tools and accidentally including noisy or sensitive files.

ctxpack is intentionally boring:

- no API calls
- no telemetry
- no account
- standard-library Python
- Markdown/XML output
- approximate token budget
- best-effort secret redaction

I would especially like feedback on ignore rules and output formats.

## Star target math

A realistic path to 100 stars:

- 20-30 from your own network and first X/Reddit posts;
- 30-50 from one good Hacker News or Reddit thread;
- 20-40 from inclusion in AI/devtool newsletters or awesome lists.

## Follow-up features that can restart attention

- JSON output.
- Clipboard support.
- GitHub Action for issue context.
- VS Code command.
- `ctxpack diff` to pack only changed files.
