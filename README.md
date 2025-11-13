<h1>quickbase-mcp</h1>
    <p>Model Context Protocol server that connects to TFG Quickbase realm and databases.
These instructions are valid only for Windows machines.</p>

<h2>Quick Start</h2>
    <ol>
        <li>Install Python and Node.js (see <a href="#languages">Languages section</a>)</li>
        <li>Clone this repository to your local machine</li>
        <li>Create your .env file (see <a href="#env-file">.env file section</a>)</li>
        <li>Run the <code>setup.bat</code> file.
        <!--<li>Set up the virtual environment (see <a href="#venv-folder">.venv folder section</a>)</li>-->
        <!--<li>Run the MCP server (see <a href="#run-mcp-server">Run MCP Server section</a>)</li>-->
        <li>Open Claude Desktop to start using the tools</li>
    </ol>

<h2>Prerequisites</h2>
    <ul>
        <li>Python 3.8 or higher</li>
        <li>Node.js 18 or higher</li>
        <li>Claude Desktop application</li>
        <li>TFG Quickbase account with API access</li>
    </ul>

<h2>Quick Setup</h2>
    <p>In the event that Python, Node.js, and the GitHub repo are correctly installed or cloned onto the running machine, users can run the <code>setup.bat</code> file to quickly download module dependencies and set up the MCP server.</p>
    <p>To run the code enter the following command into a Windows PowerShell terminal.</p>
    <pre><code>cd quickbase-mcp</code></pre>
    <pre><code>.\setup.bat</code></pre>
    <p>Follow the instructions printed out into the terminal.</p>

<h2>Set Up</h2>
    <h3>Clone Repository</h3>
        <p>First, clone this repository to your local machine:</p>
        <pre><code>git clone [repository-url]
cd quickbase-mcp</code></pre>
    <h3>Languages</h3>
        <p>Download the following packages and add both to the system PATH.</p>
        <ul>
            <li><a href="https://www.python.org/downloads/">Python</a></li>
            <li><a href="https://nodejs.org/en/download">Node.js</a></li>
        </ul>
        <p>To verify that Python and Node.js are installed correctly, open the terminal and enter the following commands.</p>
        <ul>
            <li>Python</li>
            <pre><code>python --version</code></pre>
            <p><strong>Expected output:</strong> <code>Python 3.8.0</code> or higher</p>
            <li>Node.js</li>
            <pre><code>node --version
npm --version</code></pre>
        <p><strong>Expected output:</strong> <code>v18.0.0</code> or higher for Node.js, <code>9.0.0</code> or higher for npm</p>
        </ul>
        <p><strong>Troubleshooting:</strong> If you see "command not found" or "'python' is not recognized", the software isn't installed or isn't in your PATH. Make sure to check "Add to PATH" during installation and restart your terminal.</p>
    <h3>.env file</h3>
        <p>Create a file named <code>.env</code> in the root of the quickbase-mcp directory. This file must contain information on the following Quickbase related values:</p>
<pre><code>REALM_HOSTNAME_QUICKBASE=<i>quickbase-realm-hostname</i>
API_KEY_QUICKBASE=<i>your-api-key</i>
APP_ID_TFG_DB=<i>your-app-id</i>
TABLE_ID_GRANTS_CHILDREN_FEDERAL=<i>table-id-1</i>
TABLE_ID_GRANTS_CHILDREN_STATE=<i>table-id-2</i>
TABLE_ID_GRANTS_PARENT=<i>table-id-3</i>
TABLE_ID_EXPERIENCES=<i>table-id-4</i></code></pre>
        <p>Environment variables should be named as they appear above.</p>
        <p>Most of the Quickbase environment variables can be found from the url of any table found on the TFG Quickbase website.</p>
        <ul><li>https://<mark>quickbase-realm-hostname</mark>.quickbase.com/nav/app/<mark>your-app-id</mark>/table/<mark>table-id-n</mark></li></ul>
        <p>Quickbase API tokens can be created or located on the Quickbase webpage under <i>Quickbase > My Preferences > My User Information > Manage User Tokens</i></p>
    <h3>Running Setup</h3>
        <p>Once you have created your .env file, you can run the automated setup script to install all dependencies and configure the MCP server.</p>
        <h4>Option 1: Double-click (Easiest)</h4>
            <p>Simply double-click the <code>setup.bat</code> file in File Explorer. A terminal window will open and guide you through the installation process.</p>
        <h4>Option 2: From Command Prompt</h4>
            <p>Open Command Prompt and run:</p>
            <pre><code>cd path\to\quickbase-mcp
setup.bat</code></pre>
        <h4>What the setup script does:</h4>
            <ul>
                <li>Verifies Python and Node.js are installed correctly</li>
                <li>Checks for your .env file</li>
                <li>Installs the uv package manager</li>
                <li>Creates a virtual environment</li>
                <li>Installs all required dependencies (mcp, requests, python-dotenv)</li>
                <li>Installs the MCP server to Claude Desktop</li>
            </ul>
        <p><strong>After setup completes:</strong> Close Claude Desktop completely (check Windows Task Manager to ensure it's fully closed), then restart Claude Desktop. The Quickbase MCP server should now be available.</p>
    <h3>.venv folder</h3>
        <p>The .venv folder, or virtual environment, is created using <a href="https://docs.astral.sh/uv/">uv</a>. First, install uv:</p>
        <pre><code>pip install uv</code></pre>
        <p>Then navigate to the quickbase-mcp directory and set up the environment with the correct dependencies:</p>
        <pre><code>cd quickbase-mcp</code></pre>
        <pre><code>uv venv</code></pre>
        <pre><code>uv add "mcp[cli]"</code></pre>
        <pre><code>uv add requests</code></pre>
        <pre><code>uv add python-dotenv</code></pre>

<h2>Code</h2>
    <p>All code is in the <code>source</code> folder. The code is organized into modules that correspond to the Quickbase tables.</p>
    <h3>Modules</h3>
        <ul>
            <li><code>grants_federal_children.py</code> - Contains documentation on the "Grants (Children) Federal" table.</li>
            <li><code>grants_federal_state.py</code> - Contains documentation on the "Grants (Children) State" table.</li>
            <li><code>grants_parent.py</code> - Contains documentation on the "Grants (Parent)" table.</li>
            <li><code>experiences.py</code> - Contains documentation on the "Experiences" table.</li>
            <li><code>main.py</code> - Contains the main class that interacts with the Quickbase API and MCP tools.</li>
        </ul>

<h2>MCP Server</h2>
    <h3>Development Environment</h3>
        <p>A dev environment can be set up by running the following command:</p>
            <pre><code>cd quickbase-mcp</code></pre>
            <pre><code>.venv/Scripts/activate</code></pre>
            <pre><code>uv run mcp dev source/main.py</code></pre>
        <p>It is recommended to test the code in the dev environment prior to running the MCP server.</p>
    <h3>Run MCP Server</h3>
        <p>To run the MCP server, use the following commands in the terminal:</p>
            <pre><code>cd quickbase-mcp</code></pre>
            <pre><code>.venv/Scripts/activate</code></pre>
            <pre><code>uv run mcp install source/main.py</code></pre>
        <p>This will start the MCP server and make the tools available for use.</p>

<h2>Claude</h2>
    <p>Note that the MCP server is designed to work with <a href="https://claude.ai/download">Claude Desktop</a>.</p>
    <p>The MCP tools coded here can be accessed through the MCP server, and Claude can use these tools to interact with the Quickbase data.</p>
    <p>To verify that the MCP server is running correctly, open Claude, navigate to <i>Settings</i> > <i>Developer</i>, and you should see under the <i>Local MCP Server</i> section that the added servers are running.</p>
    <p>In the event that the MCP server is not running, close Claude desktop and restart it. Make sure to force a restart through the Windows Task Manager. This reboot will ensure that the MCP server is properly connected.</p>

<h2>Additional Resources</h2>
    <p>Links to download resources needed for the program:</p>
        <ul>
            <li><a href="https://claude.ai/download">Claude Desktop</a></li>
            <li><a href="https://www.python.org/downloads/">Python</a></li>
            <li><a href="https://nodejs.org/en/download">Node.js</a></li>
        </ul>
    <p>For additional documentation and information check the following resources:</p>
        <ul>
            <li><a href="https://docs.astral.sh/uv/">uv Documentation</a></li>
            <li><a href="https://github.com/modelcontextprotocol/python-sdk">Model Context Protocol Python SDK</a></li>
            <li><a href="https://developer.quickbase.com/">Quickbase JSON RESTful API</a></li>
            <li><a href="https://helpv2.quickbase.com/hc/en-us/articles/4418310927892-Welcome-to-the-Quickbase-API-Guide">Quickbase API Guide</a></li>
            <li><a href="https://helpv2.quickbase.com/hc/en-us/articles/4418287644308-Components-of-a-Query">Quickbase Query Language</a></li>
        </ul>

<h2>What's Next?</h2>
    <p>Once your MCP server is running in Claude Desktop, you can:</p>
    <ul>
        <li>Ask Claude to search for grants in the Quickbase database</li>
        <li>Query specific tables using natural language</li>
        <li>Retrieve detailed information about grants, experiences, and more</li>
    </ul>
    <p>Try asking Claude: "Show me all federal grants in the Quickbase database" or "Search for grants related to infrastructure"</p>
