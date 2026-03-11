# Quickbase MCP Server

A Model Context Protocol server that connects Claude Desktop to TFG's Quickbase databases, enabling natural language queries of grant data.

**Platform:** Windows only

---

## Prerequisites

Before starting, ensure you have:

- **Claude Desktop** - [Download here](https://claude.ai/download)
- **TFG Quickbase account** with API access

> **Python** is installed automatically by `setup.bat` if it isn't already on your machine.

---

## Quick Setup (Recommended)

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
- Create your `.env` credentials file from the template (if it doesn't exist)
- Open Notepad so you can add your personal API key
- Install the uv package manager
- Create a virtual environment
- Install all dependencies
- Configure the MCP server in Claude Desktop

### 3. Add Your API Key

When prompted, Notepad will open with your `.env` file. The shared settings are already filled in — you only need to update:

```env
API_KEY_QUICKBASE=<replace this with your API key>
```

**To get your API key:**
1. Log in to Quickbase
2. Go to **My Preferences** → **My User Information** → **Manage User Tokens**

### 4. Restart Claude Desktop

**Important:** Fully close Claude Desktop (check Task Manager to ensure it's completely closed), then restart it.

### 5. Verify Connection

In Claude Desktop:
1. Go to **Settings** → **Developer**
2. Under **Local MCP Server**, verify the Quickbase server is running

✅ **You're ready!** Try asking Claude: *"Provide me with a brief summary of the BUILD program and tell me all the experiences TFG has had with the program. Pull this data from the Quickbase database."*

---

## Project Structure

```
quickbase-mcp/
├── src/
│   ├── main.py                        # Main MCP server class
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

4. **Install MCP server:**
   ```bash
   .venv\Scripts\activate
   uv run mcp install src/main.py
   ```

---

## Usage Examples

Once connected, you can ask Claude:

- *"Show me all federal grants in the Quickbase database"*
- *"Search for grants related to infrastructure"*
- *"Find state grants with a deadline this month"*
- *"What experiences are recorded for [client name]?"*

Claude will use the MCP tools to query your Quickbase data and provide natural language responses.

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| MCP server not showing in Claude | Fully close Claude via Task Manager, then restart |
| Python install failed | Run setup.bat as Administrator, or install manually from [python.org](https://www.python.org/downloads/) |
| .env file errors | Check file is named exactly `.env` (no .txt extension) — setup.bat auto-fixes this |
| Connection failures | Verify API key is valid in Quickbase user settings |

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
