import os
from pathlib import Path

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
import requests

from tables import grants_federal, grants_state, grants_parent, experiences
from query_docs import build_tool_description


# ==============================================================================
# READ-ONLY ENFORCEMENT
# This server is strictly read-only. It only ever queries (reads) data from
# Quickbase. It never writes, updates, inserts, or deletes records.
#
# The only permitted API endpoint is pinned to the module-level constant below.
# No other Quickbase endpoints are used anywhere in this codebase.
# ==============================================================================
_QUICKBASE_QUERY_ENDPOINT = "https://api.quickbase.com/v1/records/query"


# Load environment variables from .env
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


class QuickbaseAPI:
    """
    READ-ONLY interface to TFG's Quickbase data.

    Supports single-condition and compound AND/OR queries via a free-form
    `where` string. All requests go exclusively to the Quickbase records
    query endpoint. No write operations exist or are permitted.
    """

    # Table registry — maps internal name to config module
    _TABLE_MODULES = {
        "grants_federal_children": grants_federal
        , "grants_state_children":   grants_state
        , "grants_parent":           grants_parent
        , "experiences":             experiences
    }

    def __init__(self) -> None:
        self.realm_hostname = os.getenv("REALM_HOSTNAME_QUICKBASE")
        self.api_key        = os.getenv("API_KEY_QUICKBASE")
        self.app_id         = os.getenv("APP_ID_TFG_DB")

        # Map each table name to its Quickbase table ID from env
        self._table_ids = {
            name: os.getenv(mod.TABLE_ENV_KEY)
            for name, mod in self._TABLE_MODULES.items()
        }

        # Validate all required env vars are present at startup
        required = {
            "REALM_HOSTNAME_QUICKBASE": self.realm_hostname
            , "API_KEY_QUICKBASE":        self.api_key
            , "APP_ID_TFG_DB":            self.app_id
        }
        required.update({mod.TABLE_ENV_KEY: self._table_ids[name]
                         for name, mod in self._TABLE_MODULES.items()})
        missing = [k for k, v in required.items() if not v]
        if missing:
            raise EnvironmentError(
                f"Missing required environment variables: {', '.join(missing)}. "
                "Please check your .env file."
            )

        # Build field_mappings: {table_name: {str_field_id: label}}
        self._field_mappings = {
            name: {str(fid): label for fid, (label, _) in mod.FIELDS.items()}
            for name, mod in self._TABLE_MODULES.items()
        }

        # Build all_columns: {table_name: [field_id, ...]}
        self._all_columns = {
            name: list(mod.FIELDS.keys())
            for name, mod in self._TABLE_MODULES.items()
        }

        # Build tool descriptions once at startup
        self.documentation = {
            name: build_tool_description(mod)
            for name, mod in self._TABLE_MODULES.items()
        }

    def _resolve_columns(self, columns, table_name: str) -> list:
        """Return the full column list for '*', otherwise return as-is."""
        if columns in ("*", "", " "):
            return self._all_columns.get(table_name, [])
        if isinstance(columns, list):
            return columns
        raise ValueError("columns must be '*' or a list of field IDs")

    def _query_table(self
                     , table_name: str
                     , where: str
                     , columns
                     , top: int = 50
                     , skip: int = 0
                     ) -> dict:
        """
        READ-ONLY: Execute a Quickbase query and return labelled results.

        `where` is a Quickbase query string, e.g.:
            Single:   {232.EX.Open}
            Compound: {232.EX.Open}AND{11.IR.'this-month'}AND{82.HAS.Transportation}
        """
        if not where or not where.strip():
            raise ValueError(
                "where parameter must be a non-empty Quickbase query string, "
                "e.g. '{232.EX.Open}' or '{232.EX.Open}AND{11.IR.'this-month'}'"
            )

        resolved_columns = self._resolve_columns(columns, table_name)
        table_id = self._table_ids[table_name]

        # READ-ONLY: URL is always the pinned query endpoint — never changed.
        headers = {
            "Content-Type":    "application/json"
            , "QB-Realm-Hostname": self.realm_hostname
            , "User-Agent":      "TFG-Quickbase-MCP/1.0"
            , "Authorization":   f"QB-USER-TOKEN {self.api_key}"
        }
        body = {
            "from":    table_id
            , "select":  resolved_columns
            , "where":   where
            , "options": {"top": top, "skip": skip}
        }

        response = requests.post(
            url=_QUICKBASE_QUERY_ENDPOINT
            , headers=headers
            , params={"appId": self.app_id}
            , json=body
        )

        try:
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            raise RuntimeError(
                f"Quickbase API request failed (HTTP {response.status_code}). "
                "Check your API key and query parameters."
            ) from e

        try:
            response_dict = response.json()
        except ValueError as e:
            raise RuntimeError(
                "Quickbase API returned an unexpected non-JSON response."
            ) from e

        if "data" not in response_dict:
            raise RuntimeError(
                f"Quickbase API response missing 'data' key. Response: {response_dict}"
            )

        # Translate numeric field IDs to human-readable labels
        mappings = self._field_mappings.get(table_name, {})
        transformed = []
        for record in response_dict["data"]:
            row = {}
            for field_id, field_data in record.items():
                label = mappings.get(field_id, f"Unknown Field ({field_id})")
                row[label] = field_data["value"] if isinstance(field_data, dict) and "value" in field_data else field_data
            transformed.append(row)

        return {
            "data":     transformed
            , "fields":   response_dict.get("fields", [])
            , "metadata": response_dict.get("metadata", {})
        }


# ==============================================================================
# Initialize server and API client
# ==============================================================================
qb_api = QuickbaseAPI()
mcp = FastMCP("Quickbase API", dependencies=["requests"])


# ==============================================================================
# READ-ONLY MCP tools
# These tools exclusively query data from Quickbase. No write operations exist.
# ==============================================================================

@mcp.tool(description=qb_api.documentation["grants_federal_children"])
def grants_federal_children(
    where: str
    , columns: list = grants_federal.DEFAULT_COLUMNS
    , top: int = 50
    , skip: int = 0
) -> dict:
    return qb_api._query_table("grants_federal_children", where, columns, top, skip)


@mcp.tool(description=qb_api.documentation["grants_state_children"])
def grants_state_children(
    where: str
    , columns: list = grants_state.DEFAULT_COLUMNS
    , top: int = 50
    , skip: int = 0
) -> dict:
    return qb_api._query_table("grants_state_children", where, columns, top, skip)


@mcp.tool(description=qb_api.documentation["grants_parent"])
def grants_parent(
    where: str
    , columns: list = grants_parent.DEFAULT_COLUMNS
    , top: int = 50
    , skip: int = 0
) -> dict:
    return qb_api._query_table("grants_parent", where, columns, top, skip)


@mcp.tool(description=qb_api.documentation["experiences"])
def experiences(
    where: str
    , columns: list = experiences.DEFAULT_COLUMNS
    , top: int = 50
    , skip: int = 0
) -> dict:
    return qb_api._query_table("experiences", where, columns, top, skip)


if __name__ == "__main__":
    mcp.run()
