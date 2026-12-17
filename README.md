<p align="center"><img src="assets/logo.png" width="96" alt="Outreach2day logo"></p>

# Outreach2day MCP server and cold email skills

**[Browse 28 skills](#skills)** · [Download individual skills](https://outreach2day.com/skills) · [Connect your workspace](https://outreach2day.com/mcp)

You have 80 email slots today and 15 on Wednesday. Can you start 60 leads today if every lead needs a Wednesday follow-up? Try the [follow-up capacity skill](skills/outbound-cohort-capacity/SKILL.md) with daily totals alone. It shows why only 15 fit and which day limits your batch.

```sh
npx skills add OutreachToday/mcp --skill outbound-cohort-capacity
```

Remote MCP server for [Outreach2day](https://outreach2day.com), cold email infrastructure with its own sequencer. Your AI assistant checks and buys domains, creates mailboxes with SPF, DKIM and DMARC, runs warm-up, builds campaigns with email and LinkedIn steps and reads replies. It quotes every order; you approve it and pay on a Stripe-hosted page.

- Endpoint: `https://public.outreach2day.com/mcp` (Streamable HTTP)
- Auth: OAuth 2.1. Add the URL to your assistant and sign in with your Outreach2day account in the browser. An API key is only for CI and headless setups (see API key below)
- Pricing: $2.50 per mailbox a month with warm-up, sending engine and analytics included, minimum 12 mailboxes. Domains: $13 a year for .com, $5 for .info. LinkedIn: $29 a month per connected LinkedIn account

[![Add to Claude](https://img.shields.io/badge/Claude-Add_connector-D97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Outreach2day&connectorUrl=https%3A%2F%2Fpublic.outreach2day.com%2Fmcp)
[![Add to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en/install-mcp?name=outreach2day&config=eyJ1cmwiOiJodHRwczovL3B1YmxpYy5vdXRyZWFjaDJkYXkuY29tL21jcCJ9)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_Server-0098FF?style=flat-square&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=outreach2day&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A//public.outreach2day.com/mcp%22%7D)
[![Install in VS Code Insiders](https://img.shields.io/badge/VS_Code_Insiders-Install_Server-24bfa5?style=flat-square&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=outreach2day&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A//public.outreach2day.com/mcp%22%7D&quality=insiders)
[![Claude Code](https://img.shields.io/badge/Claude_Code-claude_mcp_add-D97757?style=flat-square&logo=claude&logoColor=white)](#claude-code)
[![Grok Build](https://img.shields.io/badge/Grok_Build-grok_mcp_add-000000?style=flat-square)](#grok-build)

[![Outreach2day MCP connector](https://glama.ai/mcp/connectors/com.outreach2day/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.outreach2day/mcp)

## Connect

Server URL: `https://public.outreach2day.com/mcp`

Add the URL to your AI assistant, then sign in with your Outreach2day account on the page the assistant opens. Turn on Prepare orders on that page to let the assistant quote orders. Claude, Cursor and VS Code also install from the buttons above.

### Claude (claude.ai, Claude Desktop and mobile)

Click **Add to Claude** above, or open Customize, Connectors, click + and choose Add custom connector. Paste `https://public.outreach2day.com/mcp`, click Add, then Connect. Claude opens the Outreach2day sign-in page. On Team and Enterprise an Owner adds the connector first under Organization settings, Connectors; members then click Connect.

### ChatGPT

Settings, Security and login: turn on Developer mode. Go to chatgpt.com/plugins, click +, name the app Outreach2day, enter `https://public.outreach2day.com/mcp` under Connection and create it. In a new chat, add Outreach2day from the tools menu; ChatGPT opens the Outreach2day sign-in page on the first tool call. In ChatGPT the app works with an existing account; orders are placed in the web app at https://app.outreach2day.com.

### Claude Code

```sh
claude mcp add --transport http -s user outreach2day https://public.outreach2day.com/mcp
```

Then in Claude Code run `/mcp`, pick `outreach2day`, choose Authenticate. Or run `claude mcp login outreach2day`.

As a plugin (MCP server plus the skills below):

```sh
/plugin marketplace add OutreachToday/mcp
/plugin install outreach2day@outreach2day
```

Then sign in the same way, from `/mcp`.

### Cursor

Click **Add to Cursor** above, or add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "outreach2day": { "url": "https://public.outreach2day.com/mcp" }
  }
}
```

Cursor shows the server as needing sign-in; sign in from Cursor Settings, MCP.

### VS Code

Click **Install in VS Code** above, or add the server to `.mcp.json` at the workspace root or to `~/.copilot/mcp-config.json` for every workspace:

```json
{
  "mcpServers": {
    "outreach2day": { "type": "http", "url": "https://public.outreach2day.com/mcp" }
  }
}
```

Start the server (MCP: List Servers); VS Code asks you to sign in.

### Windsurf (Devin Desktop)

Cascade reads `~/.config/devin/mcp_config.json` (Windows: `%APPDATA%\devin\mcp_config.json`; older Windsurf builds: `~/.codeium/windsurf/mcp_config.json`):

```json
{
  "mcpServers": {
    "outreach2day": { "serverUrl": "https://public.outreach2day.com/mcp" }
  }
}
```

Refresh the MCP servers in Cascade and sign in when asked.

In Devin CLI: `devin mcp add -s user outreach2day https://public.outreach2day.com/mcp`, then `devin mcp login outreach2day`.

### Gemini CLI

As an extension (the MCP server, `GEMINI.md` context and the skills below):

```sh
gemini extensions install https://github.com/OutreachToday/mcp
```

Then run `/mcp auth outreach2day` in Gemini CLI. The manifest is `gemini-extension.json` in this repo.

Or add the server by hand to `~/.gemini/settings.json`:

```json
{
  "mcpServers": {
    "outreach2day": { "httpUrl": "https://public.outreach2day.com/mcp" }
  }
}
```

Then run `/mcp auth outreach2day` in Gemini CLI.

### Codex CLI

```sh
codex mcp add outreach2day --url https://public.outreach2day.com/mcp
codex mcp login outreach2day
```

### Grok Build

```sh
grok mcp add --transport http outreach2day https://public.outreach2day.com/mcp
```

Then in a `grok` session open `/mcps`, select `outreach2day` and press `i` to sign in. Grok Build also opens the sign-in page on first use and keeps the token in `~/.grok/mcp_credentials.json`.

As a plugin (MCP server plus the skills below):

```sh
grok plugin install OutreachToday/mcp
```

Grok Build reads the `.claude-plugin/` manifest in this repo, so no separate manifest is needed. It also loads servers from `~/.claude.json`, `.cursor/mcp.json` and `.mcp.json`, so a server you added for Claude Code or Cursor shows up in Grok Build too.

### grok.com

Open [grok.com/connectors](https://grok.com/connectors), click New Connector, then Custom. Enter a name and the Server URL `https://public.outreach2day.com/mcp`, then sign in in the pop-up window. On Grok Business and Enterprise an admin adds the connector first: console.x.ai, Grok Business, Connectors, Add Connector, Other.

### Install script

Optional. Adds the server URL to Claude Code, Cursor, VS Code, Windsurf, Gemini CLI and Codex CLI on this computer, backs up each config file and keeps your other servers. Claude and ChatGPT use the steps above. At the end it prints the sign-in step for each client.

```sh
curl -fsSL https://outreach2day.com/install | sh
```

Windows (PowerShell):

```powershell
irm https://outreach2day.com/install.ps1 | iex
```

Read the script before running it: `curl -fsSL https://outreach2day.com/install | less`. Options: `--client <ids>`, `--use-key`, `--dry-run`, `--uninstall`.

### API key for CI and headless setups

For clients without MCP OAuth, headless machines and CI. Create a key at <https://app.outreach2day.com/api-keys>. Keys have `read`, `write` and `billing` scopes; a read-only key cannot create or buy anything.

Keep the key in the `OUTREACH2DAY_API_KEY` environment variable and reference the variable in the client config:

- Installer: `--use-key` asks for the key (input hidden); `--key ot2d_...` or `O2D_API_KEY=ot2d_...` pass it without a prompt. It saves the key to `~/.config/outreach2day/env` (mode 0600, loaded from your shell profile; Windows: a user environment variable) and writes only the variable name into each config
- Claude Code: `claude mcp add --transport http -s user outreach2day https://public.outreach2day.com/mcp --header 'Authorization: Bearer ${OUTREACH2DAY_API_KEY}'`
- Cursor, VS Code, Windsurf: `"headers": { "Authorization": "Bearer ${env:OUTREACH2DAY_API_KEY}" }`
- Gemini CLI: `"headers": { "Authorization": "Bearer ${OUTREACH2DAY_API_KEY}" }`
- Codex CLI: `codex mcp add outreach2day --url https://public.outreach2day.com/mcp --bearer-token-env-var OUTREACH2DAY_API_KEY`
- Grok Build: `grok mcp add --transport http outreach2day https://public.outreach2day.com/mcp --header 'Authorization: Bearer ${OUTREACH2DAY_API_KEY}'`
- xAI API: `"authorization": "Bearer <key>"` in the `mcp` tool (below)
- Claude and ChatGPT: sign in with the steps above

Step-by-step guides per client: <https://outreach2day.com/mcp>.

#### xAI API (Responses API)

A remote MCP tool in the Responses API. xAI sends `authorization` as the whole Authorization header, so keep the `Bearer` prefix:

```sh
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Which of my mailboxes are ready to send?",
    "tools": [{
      "type": "mcp",
      "server_label": "outreach2day",
      "server_url": "https://public.outreach2day.com/mcp",
      "authorization": "Bearer '"$OUTREACH2DAY_API_KEY"'"
    }]
  }'
```

## Tools

`get_pricing`, `check_domains`, `suggest_domains` and `check_copy` work without signing in (scope `public`). Every other tool needs a signed-in session or a key.

| Tool | Scope | What it does |
|---|---|---|
| `get_pricing` | public | Mailbox and domain prices |
| `check_domains` | public | Domain availability |
| `suggest_domains` | public | Available sending domains that look like your website |
| `check_copy` | public | Spam trigger words in a subject and body |
| `get_account_status` | read | Workspace status, next step, campaigns |
| `get_order` | read | Order status |
| `list_domains` | read | Domains and DNS status |
| `list_mailboxes` | read | Mailboxes |
| `get_warmup_status` | read | Warm-up inbox rate, spam rate per mailbox |
| `list_sequencers` | read | Connected Instantly and Smartlead accounts |
| `preflight_campaign` | read | Checks a campaign before launch |
| `get_campaign_stats` | read | Sent, replies, bounces |
| `list_replies` | read | Replies in a campaign |
| `connect_own_domains` | write | Connect domains you already own |
| `start_warmup` | write | Start warm-up |
| `create_campaign` | write | Create a draft campaign |
| `upsert_campaign_step` | write | Add, edit or remove a sequence step: email, or LinkedIn (view profile, like a post, connection request, message) and the warm branch |
| `import_campaign_contacts` | write | Import leads |
| `attach_campaign_mailboxes` | write | Attach warmed mailboxes |
| `pause_campaign` | write | Pause a campaign |
| `launch_campaign` | write | Launch after preflight passes (needs `confirm: true`) |
| `export_mailboxes_to_sequencer` | write | Send mailboxes to Instantly or Smartlead (needs `confirm: true`) |
| `quote_order` | billing | Server-priced quote for domains and mailboxes |
| `create_checkout` | billing | Stripe-hosted payment link for a confirmed quote |

Not exposed: deleting or cancelling anything, credential reveal, card-on-file purchases.

## LinkedIn steps

A campaign can mix email and LinkedIn steps. Connect your own LinkedIn account in the Outreach2day app; your assistant then builds the sequence with `create_campaign` and `upsert_campaign_step`.

- Steps (`type` in `upsert_campaign_step`): `linkedin_view` (view profile), `linkedin_like` (like the latest post), `linkedin_invite` (connection request, optional note up to 300 characters), `linkedin_message` (message to a connection). `position` places a step among the emails; after a connection request, messages go to people who accepted and the others continue with the next step
- Warm branch: when a lead answers positively, the campaign sends your prepared reply in the email thread, can send a connection request, and notifies you in Slack, Telegram or a webhook (`warm_reply_text`, `warm_invite`, `notify_url`)
- Leads: import contacts with a `linkedin_url` column (the profile URL)
- Price: $29 a month per connected LinkedIn account

## Use case: AI SDR

With this server an AI assistant can run the outbound work of an SDR in your workspace:

1. Plan mailboxes and domains for a volume target (the capacity planner skill below).
2. Quote domains and mailboxes; you approve the order and pay on the Stripe page.
3. Start warm-up and follow it until the mailboxes are ready to send.
4. Write a campaign with email and LinkedIn steps and check the copy for spam words.
5. Import your leads, attach ready mailboxes and run preflight.
6. Launch after you confirm, then read stats and replies every day.

You approve every order and every launch in the chat.

## Example prompts

1. Check if tryacme.com, getacme.co and acmehq.com are free and quote 3 domains with 12 mailboxes.
2. Show my mailboxes with a warm-up inbox rate under 80% this week.
3. Check this cold email for spam words: <text>.
4. Create a draft campaign "Q4 agencies" with 3 steps, 2, 3 and 5 days apart.
5. List replies from the last 24 hours in campaign "Q4 agencies".
6. Add LinkedIn steps to campaign "Q4 agencies": view profile, then a connection request with a note 2 days later, then a message 3 days after that.

## Skills

Pick one task below. Each link opens a readable SKILL.md. Review it before installation, then run the CLI in your project and select your assistant.

```sh
npx skills add OutreachToday/mcp --list
npx skills add OutreachToday/mcp --skill outreach2day-campaign-preflight
```

**Try a draft without connecting an account.** Ask your assistant to use campaign preflight offline. “My email draft has a positive readiness flag and zero attached mailboxes. Can I launch?” Expect HOLD and a request to check the missing sender.

**For live checks**, connect [Outreach2day MCP](https://outreach2day.com/mcp) separately. Skills starting with `outreach2day-` can use redacted examples or the tools named in each file. Workspace checks require sign-in. Live copy checks send text to Outreach2day. DNS and reputation lookups can send domains to external services. Keep sensitive data out of prompts. Review permissions before connecting. The MCP server also supports changes beyond these review workflows.

### Infrastructure

| Skill | What it checks |
|---|---|
| [Capacity planner](skills/cold-email-capacity-planner/SKILL.md) | Uses 25 emails per mailbox per working day, about 550 a month |
| [Sending domain activation check](skills/outreach2day-domain-activation/SKILL.md) | Separates DNS activation from redirect status |
| [Sending domain planner](skills/sending-domain-planner/SKILL.md) | Computes the domain count from mailboxes and mailboxes per domain |

### Operations

| Skill | What it checks |
|---|---|
| [Campaign metrics reader](skills/campaign-metrics-reader/SKILL.md) | Uses emails sent as the denominator |
| [Cold email campaign comparison](skills/outreach2day-campaign-comparison/SKILL.md) | Compares reply and bounce rates over the same time window |
| [Cold email campaign preflight](skills/outreach2day-campaign-preflight/SKILL.md) | Identifies missing contacts, steps or senders |
| [Cold email follow-up capacity](skills/outbound-cohort-capacity/SKILL.md) | Counts every email due on each send date |
| [Lead list cleaner](skills/lead-list-cleaner/SKILL.md) | Flags duplicates, missing fields and suppressed contacts before import |
| [Mailbox export readiness](skills/outreach2day-sequencer-handoff/SKILL.md) | Checks the destination account and available senders |
| [Mailbox warmup readiness](skills/outreach2day-sender-readiness/SKILL.md) | Separates confirmed senders from estimates |
| [Reply classifier](skills/cold-reply-classifier/SKILL.md) | Assigns one of ten labels, from interested to bounce, to each reply |

### Deliverability

| Skill | What it checks |
|---|---|
| [Blacklist check](skills/email-blacklist-check/SKILL.md) | Builds the right DNS queries for IP lists (reversed IP) and domain lists |
| [Bounce triage](skills/bounce-triage/SKILL.md) | Reads SMTP reply codes and enhanced status codes such as 5.1.1, 5.2.2, 5.7.1 and 5.7.26 |
| [Burned domain detector](skills/burned-domain-detector/SKILL.md) | Builds a baseline per domain from its own early weeks of sending |
| [Complaint rate guard](skills/complaint-rate-guard/SKILL.md) | Applies the public Google and Yahoo sender rules: complaints under 0.3%, aim under 0.1% |
| [Email DNS audit](skills/email-dns-audit/SKILL.md) | Finds duplicate SPF records and counts SPF DNS lookups against the limit of 10 |
| [Placement reader](skills/inbox-placement-reader/SKILL.md) | Splits results by Google Workspace, Gmail, Microsoft 365, Outlook and Yahoo |
| [Seed test planner](skills/seed-test-planner/SKILL.md) | Turns a vague goal into one testable question per plan |
| [Warmup metrics reader](skills/warmup-metrics-reader/SKILL.md) | Explains why warmup scores overstate cold email placement |

### Copy

| Skill | What it checks |
|---|---|
| [Cold email copy recheck](skills/outreach2day-copy-recheck/SKILL.md) | Checks two drafts and flags changes to the offer |
| [Copy fatigue and rotation](skills/copy-fatigue-rotation/SKILL.md) | Groups templates by opener, structure, call to action and length (wording ignored) |
| [Copy reviewer](skills/cold-email-copy-reviewer/SKILL.md) | Counts body words and flags emails over about 80 words |
| [Follow-up planner](skills/follow-up-sequence-planner/SKILL.md) | Schedules the first email plus 4 follow-ups with 2-3-5-5 day gaps: days 0, 2, 5, 10 and 15 |
| [Link checker](skills/cold-email-link-checker/SKILL.md) | Runs a regex gate for URLs, www. and bare domains across subject, body and signature |
| [Merge variable check](skills/merge-variable-render-check/SKILL.md) | Maps every {{variable}} in subjects, bodies and signatures to a column |
| [Opener writer](skills/cold-email-opener-writer/SKILL.md) | Writes the first email as a condition plus a yes/no fit question |
| [Spintax linter](skills/cold-email-spintax-linter/SKILL.md) | Detects double-brace ({{RANDOM\|a\|b}}) and single-brace ({a\|b}) syntax |
| [Subject line spintax generator](skills/subject-line-spintax-generator/SKILL.md) | Builds 3 to 8 structural families so results can be measured per family |

## Check the math locally

The [follow-up capacity](skills/outbound-cohort-capacity/SKILL.md) and [campaign comparison](skills/outreach2day-campaign-comparison/SKILL.md) skills work in chat. For reproducible numbers, run the optional [Python calculator](scripts/outbound.py) from a checkout of this repository. It reads aggregate JSON on standard input and prints the result. No account, packages or network calls required.

Use one sender pool and dates in the same timezone. Include every email step, even when two dates coincide. Exclude warming mailboxes and the proposed batch from existing commitments.

```sh
python3 scripts/outbound.py capacity <<'JSON'
{"requested":60,"steps":["2027-01-04","2027-01-06","2027-01-08"],"days":{
  "2027-01-04":{"capacity":100,"committed":20,"reserved":0},
  "2027-01-06":{"capacity":100,"committed":85,"reserved":0},
  "2027-01-08":{"capacity":100,"committed":50,"reserved":0}
}}
JSON
```

Wednesday limits the batch to 15. Defer 45 and recalculate their dates before scheduling.

For two campaigns, use matching time windows and the same event definitions. Missing events or zero sends produce null rates.

```sh
python3 scripts/outbound.py compare <<'JSON'
{"a":{"window":"last_7_days","sent":50,"replies":2},"b":{"window":"last_7_days","sent":100,"replies":3}}
JSON
```

Campaign B got one more reply but one fewer reply per 100 sends. Bounce rates are unknown.

## Privacy and support

Privacy policy: <https://outreach2day.com/privacy> (section "AI Assistants, API and MCP"). Terms: <https://outreach2day.com/terms>. Support: support@outreach2day.com or the in-app chat.

Outreach2day is operated by GROCK FOUNDATION PTE. LTD., Singapore.

## License

MIT for the contents of this repository (configs, skills, docs). The Outreach2day service is covered by its terms of service.

## Legacy local server

The earlier stdio server (Node, API key) is kept at the `legacy-stdio` tag and is no longer maintained. Use the hosted server above.
