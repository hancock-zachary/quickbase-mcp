# Quickbase MCP Server

A Model Context Protocol (MCP) server that connects AI assistants to TFG's Quickbase databases, enabling natural language queries of grant and experience data.

**Supported AI platforms:** Claude Desktop · ChatGPT (Plus/Pro/Business/Enterprise/Edu)

**Platform:** Windows only

---

## Table of Contents

- [Prerequisites](#prerequisites)
- [Step 1 — Install the Server (Required for Both Platforms)](#step-1--install-the-server-required-for-both-platforms)
- [Step 2A — Connect to Claude Desktop](#step-2a--connect-to-claude-desktop)
- [Step 2B — Connect to ChatGPT](#step-2b--connect-to-chatgpt)
- [Sample Queries](#sample-queries)
- [Claude vs. ChatGPT — What to Expect](#claude-vs-chatgpt--what-to-expect)
- [Project Structure](#project-structure)
- [Development](#development)
- [Troubleshooting](#troubleshooting)
- [Additional Resources](#additional-resources)

---

## Prerequisites

Before starting, ensure you have:

- **A TFG Quickbase account** with API access
- **An AI platform** to connect to:
  - [Claude Desktop](https://claude.ai/download) — any plan
  - [ChatGPT Desktop](https://chatgpt.com/download/) — Plus, Pro, Business, Enterprise, or Edu subscription required

> **Python** is installed automatically during setup if it isn't already on your machine.

---

## Step 1 — Install the Server (Required for Both Platforms)

This step is the same whether you're connecting to Claude Desktop or ChatGPT. It installs the MCP server on your machine and sets up your Quickbase credentials.

### 1. Clone the Repository

```bash
git clone [repository-url]
cd quickbase-mcp
```

### 2. Run Automated Setup

**Option A: Double-click** `setup.bat` in File Explorer (easiest)

**Option B: Command Prompt**
```bash
cd quickbase-mcp
setup.bat
```

The script will:
- Install Python automatically if it isn't already on your machine
- Create your `.env` credentials file from the template
- Open Notepad so you can enter your personal API key
- Install the uv package manager
- Create a virtual environment and install all dependencies
- Configure the MCP server for Claude Desktop (if installed)

### 3. Add Your API Key

When Notepad opens with your `.env` file, the shared settings are already filled in. You only need to update one line:

```env
API_KEY_QUICKBASE=<replace this with your API key>
```

**To get your API key:**
1. Log in to Quickbase
2. Go to **My Preferences** → **My User Information** → **Manage User Tokens**
3. Create a new token or copy an existing one

Save the file and close Notepad when done.

---

## Step 2A — Connect to Claude Desktop

> **Complete [Step 1](#step-1--install-the-server-required-for-both-platforms) before continuing.**

`setup.bat` automatically registers the MCP server with Claude Desktop. You just need to restart Claude for it to take effect.

### 1. Fully Close Claude Desktop

Claude must be completely shut down — not just minimized.

1. Right-click the Claude icon in your system tray → **Quit**
2. Open **Task Manager** (Ctrl+Shift+Esc) and confirm no Claude processes are running

### 2. Restart Claude Desktop

Open Claude Desktop normally.

### 3. Verify the Connection

1. Go to **Settings** → **Developer**
2. Under **Local MCP Server**, confirm the Quickbase server is listed and running

### 4. Start Querying

Type your question directly in the Claude chat window. Claude will automatically call the Quickbase tools when relevant.

**Try this to confirm everything works:**

> *"Provide me with a brief summary of the BUILD program and tell me all the experiences TFG has had with the program. Pull this data from the Quickbase database."*

✅ If Claude returns grant data, you're connected.

---

## Step 2B — Connect to ChatGPT Desktop

> **Complete [Step 1](#step-1--install-the-server-required-for-both-platforms) before continuing.**

ChatGPT supports MCP via **Developer Mode**. No additional code or API changes are required — the same server installed in Step 1 works with ChatGPT.

**Requirement:** ChatGPT Plus, Pro, Business, Enterprise, or Education subscription. ChatGPT Desktop app is required to run the MCP.

### 1. Enable Developer Mode in ChatGPT

1. Open [chat.openai.com](https://chat.openai.com) and log in
2. Click your profile icon in the top-right corner → **Settings**
3. Navigate to **Apps** → **Advanced settings** section
4. Toggle **Developer Mode** on

### 2. Add the MCP Server

In ChatGPT's Developer Mode settings, locate the MCP server configuration and add the following:

```json
{
  "mcpServers": {
    "Quickbase API": {
      "command": "uv",
      "args": [
        "run",
        "python",
        "C:\\Users\\<your-username>\\Documents\\GitHub\\quickbase-mcp\\src\\main.py"
      ]
    }
  }
}
```

> **Important:** Replace `<your-username>` with your actual Windows username (e.g., `jsmith`). The full path must match exactly where you cloned the repository in Step 1.

**To find your username:** Open File Explorer — it appears in the left panel under `C:\Users\`.

### 3. Verify the Connection

After saving, the following four tools should appear in ChatGPT's tool list:

- `grants_federal_children` — Federal grant solicitations
- `grants_state_children` — State grant solicitations
- `grants_parent` — Program-level grant data
- `experiences` — TFG client project history

If they don't appear, restart your browser and check that the path in the config exactly matches the location of `main.py` on your machine.

### 4. Start Querying

Type your question in the ChatGPT chat window. ChatGPT will call the Quickbase tools automatically when relevant.

**Try this to confirm everything works:**

> *"Show me open federal grants related to transportation from the Quickbase database."*

✅ If ChatGPT returns grant data, you're connected.

---

## Sample Queries

These work in both Claude Desktop and ChatGPT. Always tell the AI to pull data from Quickbase so it knows to use the connected tools.

**Grant research:**
- *"Search Quickbase and show me all federal grants currently open for water infrastructure projects."*
- *"Pull from Quickbase all hot grants with deadlines in the next 30 days."*
- *"Query Quickbase for state grants in California related to transportation."*

**Client eligibility:**
- *"Check Quickbase and tell me which open federal grants are eligible for local governments."*
- *"Using our Quickbase data, what grants can a tribal government apply for?"*

**Past performance:**
- *"Pull from Quickbase all TFG experiences with DOT grants."*
- *"Search Quickbase for all successful grant writing projects from FY2024."*
- *"Using Quickbase data, what is TFG's track record with the BUILD program?"*

**Cross-table research:**
- *"Using Quickbase, give me a full landscape of broadband grants — open programs, state options, and TFG's past work in this area."*
- *"Before pitching FEMA, pull from Quickbase their grant history and any TFG experiences with that agency."*

---

## Claude vs. ChatGPT — What to Expect

Both platforms use the same underlying Quickbase server and have access to the same data. The difference is in how well each AI interprets and executes complex queries.

| | Claude Desktop | ChatGPT |
|---|---|---|
| MCP support | Native, mature | Beta (Developer Mode) |
| Simple queries | Excellent | Excellent |
| Multi-step, cross-table workflows | Follows built-in workflow guidance reliably | Works, but may need more explicit prompting |
| Tool reasoning | Fully leverages operator and field documentation | Used, but behavior may vary |
| Read-only enforcement | Enforced at the server level | Same — server-level only |
| Recommended for | All use cases | Straightforward queries |

**Recommendation:** Claude Desktop is the primary recommended experience. ChatGPT works well for single-table lookups and straightforward questions. For complex multi-step research (e.g., "give me a full grant landscape for this topic area"), Claude tends to chain the tools together more reliably without additional prompting.

---

## Project Structure

```
quickbase-mcp/
├── src/
│   ├── main.py                        # MCP server + query engine
│   ├── query_docs.py                  # Shared query docs, operators, workflow guidance
│   └── tables/
│       ├── grants_federal.py          # Federal grants fields + config
│       ├── grants_state.py            # State grants fields + config
│       ├── grants_parent.py           # Parent grants fields + config
│       ├── experiences.py             # Experiences fields + config
│       └── earmarks.py               # Placeholder (not yet configured)
├── .env                               # Your credentials (not in repo)
├── .env.example                       # Credentials template
├── setup.bat                          # Automated setup script
└── README.md
```

---

## Development

### Testing in Development Environment

Before deploying changes, test in the dev environment:

```bash
cd quickbase-mcp
.venv\Scripts\activate
uv run mcp dev src/main.py
```

### Manual Installation (Advanced)

If you need to set up manually without `setup.bat`:

1. **Install uv:**
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. **Create virtual environment:**
   ```bash
   cd quickbase-mcp
   uv venv
   ```

3. **Install dependencies:**
   ```bash
   uv add "mcp[cli]"
   uv add requests
   uv add python-dotenv
   ```

4. **Install MCP server (Claude Desktop only):**
   ```bash
   .venv\Scripts\activate
   uv run mcp install src/main.py
   ```

   For ChatGPT, skip step 4 and manually add the server config as described in [Step 2B](#step-2b--connect-to-chatgpt).

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| MCP server not showing in Claude | Fully close Claude via Task Manager, then restart |
| MCP tools not appearing in ChatGPT | Check the file path in your config exactly matches `main.py` on your machine; restart your browser |
| ChatGPT Developer Mode not visible | Confirm you have a Plus, Pro, Business, Enterprise, or Edu subscription |
| Python install failed | Run `setup.bat` as Administrator, or install manually from [python.org](https://www.python.org/downloads/) |
| `.env` file errors | Confirm the file is named exactly `.env` (no `.txt` extension) — `setup.bat` auto-fixes this |
| Connection failures / no data returned | Verify your API key is valid in Quickbase under My User Information → Manage User Tokens |

---

## Additional Resources

**Documentation:**
- [uv Package Manager](https://docs.astral.sh/uv/)
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Quickbase JSON API](https://developer.quickbase.com/)
- [Quickbase API Guide](https://helpv2.quickbase.com/hc/en-us/articles/4418310927892)
- [Quickbase Query Language](https://helpv2.quickbase.com/hc/en-us/articles/4418287644308)

**Downloads:**
- [Claude Desktop](https://claude.ai/download)
- [ChatGPT](https://chat.openai.com)
