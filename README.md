# Quickbase MCP Server

A Model Context Protocol server that connects Claude Desktop to TFG's Quickbase databases, enabling natural language queries of grant data.

**Platform:** Windows only

---

## Prerequisites

Before starting, ensure you have:

- **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- **Node.js 18+** - [Download here](https://nodejs.org/en/download)
- **Claude Desktop** - [Download here](https://claude.ai/download)
- **TFG Quickbase account** with API access

**Verify installations:**
```bash
python --version  # Should show Python 3.8.0 or higher
node --version    # Should show v18.0.0 or higher
npm --version     # Should show 9.0.0 or higher
```

⚠️ **Troubleshooting:** If you see "command not found" errors, the software isn't in your PATH. Reinstall and check "Add to PATH" during installation, then restart your terminal.

---

## Quick Setup (Recommended)

### 1. Clone the Repository
```bash
git clone [repository-url]
cd quickbase-mcp
```

### 2. Create Your `.env` File

Create a file named `.env` in the `quickbase-mcp` directory with your Quickbase credentials:

```env
REALM_HOSTNAME_QUICKBASE=your-realm-hostname
API_KEY_QUICKBASE=your-api-key
APP_ID_TFG_DB=your-app-id
TABLE_ID_GRANTS_CHILDREN_FEDERAL=table-id-1
TABLE_ID_GRANTS_CHILDREN_STATE=table-id-2
TABLE_ID_GRANTS_PARENT=table-id-3
TABLE_ID_EXPERIENCES=table-id-4
```

**Finding these values:**
- Most values are in any Quickbase table URL: `https://[realm-hostname].quickbase.com/nav/app/[app-id]/table/[table-id]`
- API tokens: Go to Quickbase → My Preferences → My User Information → Manage User Tokens

### 3. Run Automated Setup

**Option A: Double-click** `setup.bat` in File Explorer (easiest)

**Option B: Command Prompt**
```bash
cd quickbase-mcp
setup.bat
```

The script will:
- Verify Python and Node.js installations
- Check for your .env file
- Install the uv package manager
- Create a virtual environment
- Install all dependencies
- Configure the MCP server in Claude Desktop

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
├── source/
│   ├── main.py                        # Main MCP server class
│   ├── grants_federal_children.py     # Federal grants table
│   ├── grants_state_children.py       # State grants table
│   ├── grants_parent.py               # Parent grants table
│   └── experiences.py                 # Experiences table
├── .env                               # Your credentials (not in repo)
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
uv run mcp dev source/main.py
```

### Manual Installation (Advanced)

If you need to set up manually without `setup.bat`:

1. **Install uv:**
   ```bash
   pip install uv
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
   uv run mcp install source/main.py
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
| "Command not found" errors | Verify Python/Node.js are in PATH, restart terminal |
| .env file errors | Check file is named exactly `.env` (no .txt extension) |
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
- [Python](https://www.python.org/downloads/)
- [Node.js](https://nodejs.org/en/download)
