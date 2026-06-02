# LetterBucket MCP

> Use LetterBucket directly from your AI assistant via MCP

[![MCP Compatible](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io)
[![Transport](https://img.shields.io/badge/transport-HTTP-green)](https://docs.letterbucket.com/mcp)
[![LetterBucket](https://img.shields.io/badge/LetterBucket-newsletter%20platform-orange)](https://letterbucket.com)

---

## What is LetterBucket?

[LetterBucket](https://letterbucket.com) is a newsletter platform built for independent creators, writers, and solopreneurs who want to grow an audience and send email newsletters. It includes a powerful post editor, subscriber management, analytics, custom domain support, and an AI writing assistant — everything you need to run a newsletter from one place.

---

## What is this MCP?

This repository documents the official **LetterBucket MCP server** — a [Model Context Protocol](https://modelcontextprotocol.io) server that gives your AI assistant direct access to LetterBucket's full documentation knowledge base.

Once connected, your assistant can answer questions about any LetterBucket feature, walk you through setup tasks, and help you get the most out of the platform — without you ever leaving your editor.

**MCP server URL:** `https://docs.letterbucket.com/mcp`

---

## Why use the MCP?

- **Stay in your editor** — ask your AI assistant about LetterBucket features without switching tabs or searching docs
- **Step-by-step guidance** — get help with setup tasks like custom domains, subscriber segments, or welcome emails
- **Context-aware writing** — your assistant understands LetterBucket while you draft your newsletter
- **Faster than docs** — get precise answers instantly instead of browsing documentation manually

---

## Prerequisites

- A [LetterBucket account](https://letterbucket.com) (free to create)
- A compatible MCP client (see list below)
- No API key required — the MCP server is public

---

## What's inside the knowledge base?

The MCP gives your assistant access to documentation covering:

- Getting started & account setup
- Writing & post editor
- Subscribers & segments
- Subscription forms
- Analytics & post performance
- Custom domain configuration
- Email settings & deliverability
- AI writing assistant
- Billing & plans
- Team members & permissions

---

## Supported Clients

| Client | Status |
|--------|--------|
| [Claude Desktop](https://claude.ai/download) | ✅ Supported |
| [Cursor](https://cursor.com) | ✅ Supported |
| [Windsurf](https://windsurf.com) | ✅ Supported |
| [VS Code (GitHub Copilot)](https://code.visualstudio.com) | ✅ Supported |
| [Cline](https://github.com/cline/cline) | ✅ Supported |

---

## Installation

### Claude Desktop

Edit your Claude Desktop config file:
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "letterbucket": {
      "url": "https://docs.letterbucket.com/mcp"
    }
  }
}
```

Restart Claude Desktop after saving.

---

### Cursor

Add to your global MCP config at `~/.cursor/mcp.json`, or create a project-level config at `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "letterbucket": {
      "url": "https://docs.letterbucket.com/mcp"
    }
  }
}
```

---

### Windsurf

Edit `~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "letterbucket": {
      "url": "https://docs.letterbucket.com/mcp"
    }
  }
}
```

---

### VS Code (GitHub Copilot)

Create or edit `.vscode/mcp.json` in your project:

```json
{
  "servers": {
    "letterbucket": {
      "url": "https://docs.letterbucket.com/mcp"
    }
  }
}
```

---

### Cline

Open Cline settings → MCP Servers → Add Server, and enter:

```json
{
  "mcpServers": {
    "letterbucket": {
      "url": "https://docs.letterbucket.com/mcp"
    }
  }
}
```

---

## Example Prompts

Once connected, try these prompts with your AI assistant:

### Getting started
- `"How do I create a LetterBucket account?"`
- `"Walk me through setting up a custom domain on LetterBucket"`
- `"What's the difference between LetterBucket's plans?"`

### Writing & content
- `"How do I schedule a newsletter post in LetterBucket?"`
- `"What AI writing features does LetterBucket have?"`
- `"How do I add a poll to my newsletter?"`

### Subscribers & analytics
- `"How do I create a subscriber segment in LetterBucket?"`
- `"How do I embed a subscription form on my website?"`
- `"What metrics can I see in LetterBucket analytics?"`

### Settings & integrations
- `"How do I invite a team member to my newsletter?"`
- `"How do I set up DKIM and DMARC for my sending domain?"`

---

## Tools Reference

The MCP server exposes two tools:

| Tool | Description |
|------|-------------|
| `search_letter_bucket_knowledge_base` | Semantic search across the full LetterBucket documentation. Use it for broad or conceptual questions. |
| `query_docs_filesystem_letter_bucket_knowledge_base` | Read specific documentation pages by path. Use it when you need the full content of a particular guide. |

Your AI assistant selects the right tool automatically based on your question.

---

## Python Demo

A ready-to-run Python script is included to search the knowledge base directly from your terminal.

**Install dependencies:**

```bash
pip install -r requirements.txt
```

**Run:**

```bash
python main.py "how to set up a custom domain"
python main.py "subscriber segments"
python main.py "welcome email automation"
```

The script connects to the MCP server, initializes a session, and prints the documentation results for your query.

---

## Contributing

Contributions are welcome! If you want to add a config snippet for a new MCP client, improve the example prompts, or fix outdated information, open a pull request.

This repository is licensed under the [MIT License](LICENSE).

---

## Links

- [LetterBucket](https://letterbucket.com) — create your free account
- [LetterBucket Documentation](https://docs.letterbucket.com) — full docs
- [LetterBucket Pricing](https://letterbucket.com/pricing) — plans & pricing
