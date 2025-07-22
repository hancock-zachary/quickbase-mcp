<h1>quickbase-mcp</h1>
    <p>Model Context Protocol server that connects to TFG Quickbase realm and databases.</p>

<h2>Set Up</h2>
    <h3>Python and Node.js</h3>
        <p>Download Python (version 12.0+) and Node.js, and add both to the system PATH.</p>
    <h3>.env file</h3>
        <p>The .env file, or environment variables, must contain information on the following Quickbase related values:</p>
            <pre><code>REALM_HOSTNAME_QUICKBASE=<i>your-quickbase-hostname</i><br>API_KEY_QUICKBASE=<i>your-api-key</i><br>APP_ID_TFG_DB=<i>your-app-id</i><br>TABLE_ID_GRANTS_CHILDREN_FEDERAL=<i>table-id-1</i><br>TABLE_ID_GRANTS_CHILDREN_STATE=<i>table-id-2</i><br>TABLE_ID_GRANTS_PARENT=table-id-3<br>TABLE_ID_EXPERIENCES=<i>table-id-4</i></code></pre>
        <p>Environment variables should be named as they appear above.</p>
    <h3>.venv folder</h3>
        <p>The .venv folder, or virtual environment, is created using <a href="https://docs.astral.sh/uv/">uv</a>. The following commands set up the environment with the correct dependencies. Open the terminal and run the following commands:</p>
            <pre><code>uv init quickbase-mcp</code></pre>
            <pre><code>cd quickbase-mcp</code></pre>
            <pre><code>uv add "mcp[cli]"</code></pre>
            <pre><code>uv add requests</code></pre>

<h2>Code</h2>
    <p>All code is in the <code>source</code> folder. The code is organized into modules that correspond to the Quickbase tables.</p>
    <h3>Modules</h3>
        <ul>
            <li><code>grants_federal_children.py</code> - Accesses the "Grants (Children) Federal" table.</li>
            <li><code>grants_federal_state.py</code> - Accesses the "Grants (Children) State" table.</li>
            <li><code>grants_parent.py</code> - Accesses the "Grants (Parent)" table.</li>
            <li><code>experiences.py</code> - Accesses the "Experiences" table.</li>
        </ul>

<h2>MCP Server</h2>
    <p>To run the MCP server, use the following commands in the terminal:</p>
        <pre><code>uv run mcp install source/experiences.py</code></pre>
    <p>Replace <code>experiences.py</code> with the desired module name to install that specific module.</p>
    <p>This will start the MCP server and make the tools available for use.</p>
    <h3>Dev Environment</h3>
        <p>A dev environment can be set up by running the following command:</p>
            <pre><code>uv run mcp dev source/experiences.py</code></pre>
        <p>To run the dev environment with another module, replace <code>experiences.py</code> with the desired module name.</p>

<h2>Claude</h2>
    <p>Note that the MCP server is designed to work with <a href="https://claude.ai/download">Claude Desktop</a>.</p>
    <p>The MCP tools coded here can be accessed through the MCP server, and Claude can use these tools to interact with the Quickbase data.</p>
    <p>To verify that the MCP server is running correctly, open Claude, navigate to <i>Settings</i> > <i>Developer</i>, and you should see under the <i>Local MCP Server</i> section that the added servers are running.</p>
    <p>In the event that the MCP server is not running, close Claude desktop and restart it. Make sure to force a restart through the Windows Task Manager. This reboot will ensure that the MCP server is properly connected.</p>
