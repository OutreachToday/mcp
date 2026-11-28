# Gemini CLI extensions gallery

The gallery at https://geminicli.com/extensions crawls public repositories with the `gemini-cli-extension` topic once a day. There is no form and no review.

- Manifest: `gemini-extension.json` at the repo root. The gallery shows its `name`, `version` and `description`.
- Repo topics: `gemini-cli-extension`, `mcp`, `mcp-server`, `cold-email`, `linkedin`, `linkedin-automation`, `ai-sdr`, `sales-automation` (and others; `gh repo view OutreachToday/mcp --json repositoryTopics`).
- Install: `gemini extensions install https://github.com/OutreachToday/mcp`
- Sign-in: `/mcp auth outreach2day` in Gemini CLI.

**Description in the manifest** [130]
```
Cold email infrastructure: domains, mailboxes with SPF, DKIM and DMARC, warm-up, campaigns with email and LinkedIn steps, replies.
```

To change the gallery text, edit `description` in `gemini-extension.json` and bump `version`.
