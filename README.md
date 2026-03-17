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
  - [ChatGPT Desktop](https://openai.com/chatgpt/download/) — Plus, Pro, Business, Enterprise, or Edu subscription required. **Note: MCP requires the ChatGPT Desktop app — the web version does not support it.**

> **Python** is installed automatically during setup if it isn't already on your machine.

---

## Step 1 — Install the Server (Required for Both Platforms)

This step is the same whether you're connecting to Claude Desktop or ChatGPT. It installs the MCP server on your machine and sets up your Quickbase credentials.

### 1. Download the Files

No Git or command line needed for this step.

1. Go to the repository page on GitHub
2. Click the green **Code** button → **Download ZIP**
3. Once downloaded, right-click the ZIP file → **Extract All**
4. When asked where to extract, choose **Documents** and click **Extract**

You should now have a folder at:
```
C:\Users\<your-username>\Documents\quickbase-mcp
```

### 2. Set Up Your Credentials File

The repository includes a template credentials file called `.env.example`. You need to make a copy of it named `.env` and add your API key to it.

1. Open the `quickbase-mcp` folder in File Explorer
2. Find the file named `.env.example`
3. Make a copy of it (right-click → **Copy**, then right-click in the same folder → **Paste**)
4. Rename the copy from `.env.example - Copy` to `.env`
   - If Windows adds `.txt` to the end (making it `.env.txt`), rename it again to remove the `.txt`
5. Open `.env` in Notepad and find this line:
   ```
   API_KEY_QUICKBASE=<replace this with your API key>
   ```
6. Replace `<replace this with your API key>` with your actual key and save the file

**To get your Quickbase API key:**
1. Log in to Quickbase
2. Go to **Profile and preferences** → **Profile** → **My User Information** → **Manage User Tokens**
3. Create a new token or copy an existing one

### 3. Run Automated Setup

**Double-click** `setup.bat` in the `quickbase-mcp` folder.

The script will:
- Install Python automatically if it isn't already on your machine
- Install the uv package manager
- Create a virtual environment and install all dependencies
- Configure the MCP server for Claude Desktop (if installed)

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

**Requirements:**
- ChatGPT Plus, Pro, Business, Enterprise, or Education subscription
- The **ChatGPT Desktop app** — [download here](https://openai.com/chatgpt/download/). The web version at chat.openai.com does **not** support MCP.

### 1. Enable Developer Mode in ChatGPT Desktop

1. Open the **ChatGPT Desktop app** (not the website)
2. Click your profile icon → **Settings**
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
        "C:\\Users\\<your-username>\\Documents\\quickbase-mcp\\src\\main.py"
      ]
    }
  }
}
```

> **Important:** Replace `<your-username>` with your actual Windows username (e.g., `jsmith`). If you extracted the ZIP to a different location in Step 1, update the path to match.

**To find your username:** Open File Explorer — it appears in the left panel under `C:\Users\`.

### 3. Verify the Connection

After saving, the following four tools should appear in ChatGPT's tool list:

- `grants_federal_children` — Federal grant solicitations
- `grants_state_children` — State grant solicitations
- `grants_parent` — Program-level grant data
- `experiences` — TFG client project history

If they don't appear, restart the ChatGPT Desktop app and check that the path in the config exactly matches the location of `main.py` on your machine.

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
| MCP tools not appearing in ChatGPT | Check the file path in your config exactly matches `main.py` on your machine; restart the ChatGPT Desktop app |
| ChatGPT Developer Mode not visible | Confirm you are using the **Desktop app** (not the website) and have a Plus, Pro, Business, Enterprise, or Edu subscription |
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
- [ChatGPT Desktop](https://openai.com/chatgpt/download/)
