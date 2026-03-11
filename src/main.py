#%%
# Import modules and libraries.
# Import first-party libraries.
import json
import os
from pathlib import Path

# Import third-party libraries.
from dotenv import load_dotenv  # To read variables from the .env file
from mcp.server.fastmcp import FastMCP
import requests

# Import documentation and field mappings from the other files.
from experiences import column_field_values as experiences_columns
from experiences import field_mappings as experiences_field_mapping
from experiences import function_documentation as experiences_def_doc

from grants_federal_children import column_field_values as grant_fed_child_columns
from grants_federal_children import field_mappings as grant_fed_child_field_mapping
from grants_federal_children import function_documentation as grant_fed_child_def_doc

from grants_parent import column_field_values as grant_parent_columns
from grants_parent import field_mappings as grant_parent_field_mapping
from grants_parent import function_documentation as grant_parent_def_doc

from grants_state_children import column_field_values as grant_state_child_columns
from grants_state_children import field_mappings as grant_state_child_field_mapping
from grants_state_children import function_documentation as grant_state_child_def_doc


# ==============================================================================
# READ-ONLY ENFORCEMENT
# This server is strictly read-only. It only ever queries (reads) data from
# Quickbase. It never writes, updates, inserts, or deletes records.
#
# Enforcement mechanism: the only permitted API endpoint is pinned to the
# module-level constant below. No other Quickbase endpoints are used anywhere
# in this codebase. Adding write capability would require deliberately changing
# this constant and the _query_table method — this is intentional friction.
# ==============================================================================
_QUICKBASE_QUERY_ENDPOINT = "https://api.quickbase.com/v1/records/query"


#%%
# Identify key environment variables and format system to pull values.
env_path = Path(__file__).resolve().parent.parent / '.env'  # Define the path to the .env file
load_dotenv(dotenv_path=env_path)  # Load the .env file


#%%
# Create a single class that can access many different Quickbase API endpoints.
class QuickbaseAPI:
    """
    A READ-ONLY interface to Quickbase API for TFG data.

    This class is intentionally restricted to querying (reading) data only.
    It does not support and will never support creating, updating, or
    deleting records in Quickbase. All requests go exclusively to the
    Quickbase records query endpoint (_QUICKBASE_QUERY_ENDPOINT).
    """

    def __init__(self) -> None:
        self.realm_hostname = os.getenv("REALM_HOSTNAME_QUICKBASE")
        self.api_key = os.getenv("API_KEY_QUICKBASE")
        self.app_id = os.getenv("APP_ID_TFG_DB")
        self.table_id_grants_federal_children = os.getenv("TABLE_ID_GRANTS_CHILDREN_FEDERAL")
        self.table_id_grants_state_children = os.getenv("TABLE_ID_GRANTS_CHILDREN_STATE")
        self.table_id_grants_parent = os.getenv("TABLE_ID_GRANTS_PARENT")
        self.table_id_experiences = os.getenv("TABLE_ID_EXPERIENCES")

        # Validate that all required environment variables loaded successfully.
        # Fail immediately at startup with a clear message rather than
        # crashing with a confusing error during a query.
        missing = [name for name, val in {
            "REALM_HOSTNAME_QUICKBASE": self.realm_hostname,
            "API_KEY_QUICKBASE": self.api_key,
            "APP_ID_TFG_DB": self.app_id,
            "TABLE_ID_GRANTS_CHILDREN_FEDERAL": self.table_id_grants_federal_children,
            "TABLE_ID_GRANTS_CHILDREN_STATE": self.table_id_grants_state_children,
            "TABLE_ID_GRANTS_PARENT": self.table_id_grants_parent,
            "TABLE_ID_EXPERIENCES": self.table_id_experiences,
        }.items() if not val]
        if missing:
            raise EnvironmentError(
                f"Missing required environment variables: {', '.join(missing)}. "
                "Please check your .env file."
            )

        self.documentation = {
            "grants_federal_children": grant_fed_child_def_doc
            , "grants_state_children": grant_state_child_def_doc
            , "grants_parent": grant_parent_def_doc
            , "experiences": experiences_def_doc
        }

        self.field_mappings = {
            "grants_federal_children": grant_fed_child_field_mapping
            , "grants_state_children": grant_state_child_field_mapping
            , "grants_parent": grant_parent_field_mapping
            , "experiences": experiences_field_mapping
        }

        self.all_columns = {
            "grants_federal_children": grant_fed_child_columns
            , "grants_state_children": grant_state_child_columns
            , "grants_parent": grant_parent_columns
            , "experiences": experiences_columns
        }

    def _resolve_columns(self
                         , columns
                         , table_type: str
                         ):
        """
        Resolve columns parameter - if '*', ' ', or '', return all columns for the table type.
        """
        if columns in ('*', '', ' '):
            return self.all_columns.get(table_type, [])
        elif isinstance(columns, list):
            return columns
        else:
            raise ValueError("columns parameter must be either '*' or a list of column IDs")

    def _validate_inputs(self
                         , lookup_field_label: int
                         , lookup_method: str
                         , columns: list
                         ) -> str:
        """
        Validate common inputs for all query methods.
        """
        if lookup_field_label is None:
            raise ValueError("Enter column lookup field label value.")
        if lookup_field_label not in columns:
            raise ValueError("The column lookup field label value needs to be included within the selected columns.")

        if lookup_method is None:
            raise ValueError("Enter a lookup method value.")
        lookup_method = lookup_method.strip().upper()
        valid_methods = ("CT", "XCT", "HAS", "XHAS", "EX", "TV", "XTV", "XEX", "SW", "XSW", "BF", "OBF", "AF", "OAF", "IR", "XIR", "LT", "LTE", "GT", "GTE")
        if lookup_method not in valid_methods:
            raise ValueError(f"Verify the lookup_method is one of the following: {', '.join(valid_methods)}")

        return lookup_method

    def _query_table(self
                     , table_id: str
                     , table_type: str
                     , lookup_field_label: int
                     , lookup_method: str
                     , lookup_value: str
                     , columns: list
                     , top: int = 50
                     , skip: int = 0
                     ) -> dict:
        """
        READ-ONLY: Query a Quickbase table and return matching records.

        Sends a POST request exclusively to _QUICKBASE_QUERY_ENDPOINT.
        No data is written, modified, or deleted in Quickbase at any point.
        """
        # Resolve columns (handle '*' case)
        resolved_columns = self._resolve_columns(columns, table_type)

        # Validate inputs
        lookup_method = self._validate_inputs(lookup_field_label, lookup_method, resolved_columns)

        # READ-ONLY: URL is always the pinned query endpoint — never changed.
        url = _QUICKBASE_QUERY_ENDPOINT
        headers = {
            "Content-Type": "application/json"
            , "QB-Realm-Hostname": self.realm_hostname
            , "User-Agent": "TFG-Quickbase-MCP/1.0"
            , "Authorization": f"QB-USER-TOKEN {self.api_key}"
        }
        parameters = {"appId": self.app_id}
        body = {
            "from": table_id
            , "select": resolved_columns
            , "where": f"{{{lookup_field_label}.{lookup_method}.{lookup_value}}}"
            , "options": {"top": top, "skip": skip}
        }

        # Request data from the Quickbase API (READ-ONLY query)
        response = requests.post(url=url, headers=headers, params=parameters, json=body)

        # Raise a clear error for bad HTTP status codes (401 bad key, 403, 500, etc.)
        try:
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            raise RuntimeError(
                f"Quickbase API request failed (HTTP {response.status_code}). "
                "Check your API key and query parameters."
            ) from e

        # Parse JSON response
        try:
            response_dict = response.json()
        except ValueError as e:
            raise RuntimeError("Quickbase API returned an unexpected non-JSON response.") from e

        # Confirm the expected data structure is present
        if 'data' not in response_dict:
            raise RuntimeError(
                f"Quickbase API response missing 'data' key. Response: {response_dict}"
            )

        # Transform data using appropriate field mappings
        field_mappings = self.field_mappings.get(table_type, {})
        transformed_data = []

        for record in response_dict['data']:
            transformed_record = {}
            for field_id, field_data in record.items():
                # Get the readable label, fallback to original ID if not found
                label = field_mappings.get(field_id, f"Unknown Field ({field_id})")

                # Extract the value if it's nested in a 'value' key
                if isinstance(field_data, dict) and 'value' in field_data:
                    transformed_record[label] = field_data['value']
                else:
                    transformed_record[label] = field_data

            transformed_data.append(transformed_record)

        return {
            'data': transformed_data
            , 'fields': response_dict.get('fields', [])
            , 'metadata': response_dict.get('metadata', {})
        }

    def query_grants_federal_children(self
                                      , lookup_field_label: int
                                      , lookup_method: str
                                      , lookup_value: str
                                      , columns: list = [3, 7, 8, 9, 10, 11, 12, 13, 16, 17, 19, 22, 24, 25, 26, 45, 46, 47, 53, 55, 56, 57, 59, 62, 77, 82, 85, 125, 132, 148, 152, 153, 181, 186, 188, 194, 196, 210, 215, 216, 232, 271]
                                      , top: int = 50
                                      , skip: int = 0
                                      ):
        """READ-ONLY: Access the TFG research data within the Quickbase "Grants (Children) Federal" table."""
        return self._query_table(
            table_id=self.table_id_grants_federal_children
            , table_type="grants_federal_children"
            , lookup_field_label=lookup_field_label
            , lookup_method=lookup_method
            , lookup_value=lookup_value
            , columns=columns
            , top=top
            , skip=skip
        )

    def query_grants_state_children(self
                                    , lookup_field_label: int
                                    , lookup_method: str
                                    , lookup_value: str
                                    , columns: list = [3, 10, 13, 14, 15, 18, 22, 23, 26, 41, 64, 66, 67, 68, 71, 73, 74, 75, 78, 87, 93, 95, 96, 107, 108]
                                    , top: int = 50
                                    , skip: int = 0
                                    ):
        """READ-ONLY: Access the TFG state grants data within the Quickbase "Grants (Children) State" table."""
        return self._query_table(
            table_id=self.table_id_grants_state_children
            , table_type="grants_state_children"
            , lookup_field_label=lookup_field_label
            , lookup_method=lookup_method
            , lookup_value=lookup_value
            , columns=columns
            , top=top
            , skip=skip
        )

    def query_grants_parent(self
                            , lookup_field_label: int
                            , lookup_method: str
                            , lookup_value: str
                            , columns: list = [3, 6, 9, 10, 15, 16, 21, 22, 23, 35, 42, 44, 45, 46, 53, 54, 55, 56, 64, 65, 66]
                            , top: int = 50
                            , skip: int = 0
                            ):
        """READ-ONLY: Access the TFG experience data within the Quickbase "Grants (Parent)" table."""
        return self._query_table(
            table_id=self.table_id_grants_parent
            , table_type="grants_parent"
            , lookup_field_label=lookup_field_label
            , lookup_method=lookup_method
            , lookup_value=lookup_value
            , columns=columns
            , top=top
            , skip=skip
        )

    def query_experiences(self
                          , lookup_field_label: int
                          , lookup_method: str
                          , lookup_value: str
                          , columns: list = [3, 97, 98, 99, 100, 139, 157, 160, 162, 173, 174, 232, 384, 394]
                          , top: int = 50
                          , skip: int = 0
                          ):
        """READ-ONLY: Access the TFG experience data within the Quickbase "Experiences" table."""
        return self._query_table(
            table_id=self.table_id_experiences
            , table_type="experiences"
            , lookup_field_label=lookup_field_label
            , lookup_method=lookup_method
            , lookup_value=lookup_value
            , columns=columns
            , top=top
            , skip=skip
        )

qb_api = QuickbaseAPI()  # Initialize the QuickbaseAPI class.


#%%
# Initialize the Quickbase MCP server.
mcp = FastMCP("Quickbase API", dependencies=["requests"])


#%%
# READ-ONLY MCP tool wrappers.
# These tools exclusively query data from Quickbase. They do not write,
# update, insert, or delete any records. No write operations exist anywhere
# in this server.

@mcp.tool(description=qb_api.documentation.get("grants_federal_children"))
def grants_federal_children(lookup_field_label: int
                            , lookup_method: str
                            , lookup_value: str
                            , columns: list = [3, 7, 8, 9, 10, 11, 12, 13, 16, 17, 19, 22, 24, 25, 26, 45, 46, 47, 53, 55, 56, 57, 59, 62, 77, 82, 85, 125, 132, 148, 152, 153, 181, 186, 188, 194, 196, 210, 215, 216, 232, 271]
                            , top: int = 50
                            , skip: int = 0
                            ) -> dict:
    return qb_api.query_grants_federal_children(lookup_field_label, lookup_method, lookup_value, columns, top, skip)

@mcp.tool(description=qb_api.documentation.get("grants_state_children"))
def grants_state_children(lookup_field_label: int
                          , lookup_method: str
                          , lookup_value: str
                          , columns: list = [3, 10, 13, 14, 15, 18, 22, 23, 26, 41, 64, 66, 67, 68, 71, 73, 74, 75, 78, 87, 93, 95, 96, 107, 108]
                          , top: int = 50
                          , skip: int = 0
                          ) -> dict:
    return qb_api.query_grants_state_children(lookup_field_label, lookup_method, lookup_value, columns, top, skip)

@mcp.tool(description=qb_api.documentation.get("grants_parent"))
def grants_parent(lookup_field_label: int
                  , lookup_method: str
                  , lookup_value: str
                  , columns: list = [3, 6, 9, 10, 15, 16, 21, 22, 23, 35, 42, 44, 45, 46, 53, 54, 55, 56, 64, 65, 66]
                  , top: int = 50
                  , skip: int = 0
                  ) -> dict:
    return qb_api.query_grants_parent(lookup_field_label, lookup_method, lookup_value, columns, top, skip)

@mcp.tool(description=qb_api.documentation.get("experiences"))
def experiences(lookup_field_label: int
                , lookup_method: str
                , lookup_value: str
                , columns: list = [3, 97, 98, 99, 100, 139, 157, 160, 162, 173, 174, 232, 384, 394]
                , top: int = 50
                , skip: int = 0
                ) -> dict:
    return qb_api.query_experiences(lookup_field_label, lookup_method, lookup_value, columns, top, skip)


#%%
# Run MCP when document is run standalone.
if __name__ == "__main__":
    mcp.run()
