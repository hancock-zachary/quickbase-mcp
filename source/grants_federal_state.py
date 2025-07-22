#%%
# Import modules and libraries.
from dotenv import load_dotenv  # To read variables from the .env file
import json
from mcp.server.fastmcp import FastMCP
import os
from pathlib import Path
import requests


#%%
# Identify key environment variables and format system to pull values.
os.environ["PATH"] += r";C:\Program Files\nodejs"  # Ensure Node.js and npx/npm are available in PATH
env_path = Path(__file__).resolve().parent.parent / '.env'  # Define the path to the .env file
load_dotenv(dotenv_path=env_path)  # Load the .env file


#%%
# Initialize the Quickbase MCP server.
mcp = FastMCP("Quickbase API", dependencies=["requests"])


#%%
# Identify Quickbase key environment variables.
REALM_HOSTNAME_QB = os.getenv("REALM_HOSTNAME_QUICKBASE")
API_KEY_QB = os.getenv("API_KEY_QUICKBASE")  # Pull in API key.
APP_ID_TFG_DB = os.getenv("APP_ID_TFG_DB")
TABLE_ID_GRANTS_CHILDREN_STATE = os.getenv("TABLE_ID_GRANTS_CHILDREN_STATE")


#%%
# Access the data from the "Grants (Children) State" table in Quickbase.
@mcp.tool()
def main(lookup_field_label: int
                       , lookup_method: str
                       , lookup_value: str
                       , columns: list = [3, 10, 13, 14, 15, 18, 22, 23, 26, 41, 64, 66, 67, 68, 71, 73, 74, 75, 78, 87, 93, 95, 96]
                       , top: int = 50
                       , skip: int = 0) -> dict:
    """
    Purpose: Access the TFG experience data within the Quickbase \"Grants (Parent)\" table.
    Required Parameters:
        lookup_field_label:
            - Is a numeric value that corresponds to a data field within the Quickbase database.
            - Ex: 3 has a label of \"Record ID#\", in Quickbase values under label 3 are the values of \"Record ID#\". Those values have a data type of \"Numeric\".
            - Input must be equal to one of the following values:
                - 1 -> Label: \"Date Created\"                              |   Type: Date / Time
                - 2 -> Label: \"Date Modified\"                             |   Type: Date / Time
                - 3 -> Label: \"Record ID#\"                                |   Type: Numeric
                - 4 -> Label: \"Record Owner\"                              |   Type: User
                - 5 -> Label: \"Last Modified By\"                          |   Type: User
                - 10 -> Label: \"Grant\"                                    |   Type: Text
                - 12 -> Label: \"Related Grant\"                            |   Type: Numeric
                - 13 -> Label: \"Application Due Date\"                     |   Type: Date
                - 14 -> Label: \"Solicitation Released\"                    |   Type: Date
                - 15 -> Label: \"Rolling Due Date\"                         |   Type: Checkbox
                - 16 -> Label: \"Link to background information\"           |   Type: URL
                - 17 -> Label: \"Grant - Link to SharePoint Parent Folder\" |   Type: URL
                - 18 -> Label: \"Parent\"                                   |   Type: Text
                - 19 -> Label: \"Parent - Grant - Topic\"                   |   Type: Multi-select Text
                - 22 -> Label: \"Related State\"                            |   Type: Text
                - 23 -> Label: \"State Name\"                               |   Type: Text
                - 24 -> Label: \"Experience records\"                       |   Type: Report Link
                - 25 -> Label: \"Add Experience\"                           |   Type: Formula - URL
                - 26 -> Label: \"Grant - Fiscal Year\"                      |   Type: Text - Multiple Choice
                - 27 -> Label: \"Profile and Summary\"                      |   Type: File Attachment
                - 29 -> Label: \"Topic\"                                    |   Type: Multi-select Text
                - 41 -> Label: \"Related State Department\"                 |   Type: Text
                - 64 -> Label: \"Related Agency\"                           |   Type: Numeric
                - 65 -> Label: \"State Agency\"                             |   Type: Text
                - 66 -> Label: \"Simple Funding\"                           |   Type: Text - Multi-line
                - 67 -> Label: \"Simple Eligibility\"                       |   Type: Text - Multi-line
                - 68 -> Label: \"Simple Summary\"                           |   Type: Text - Multi-line
                - 69 -> Label: \"Detailed Summary\"                         |   Type: Text - Multi-line
                - 70 -> Label: \"Eligible Applicants\"                      |   Type: Text - Multi-line
                - 71 -> Label: \"Award Range\"                              |   Type: Text
                - 72 -> Label: \"Contacts\"                                 |   Type: Text - Multi-line
                - 73 -> Label: \"TFG Notes\"                                |   Type: Text - Multi-line
                - 74 -> Label: \"Matching and Cost Sharing\"                |   Type: Text - Multi-line
                - 75 -> Label: \"Funding Details\"                          |   Type: Text - Multi-line
                - 78 -> Label: \"Match %\"                                  |   Type: Text - Multiple Choice
                - 79 -> Label: \"Experience records2\"                      |   Type: Report Link
                - 80 -> Label: \"Add Experience2\"                          |   Type: Formula - URL
                - 81 -> Label: \"Application Due Label\"                    |   Type: Formula - Text
                - 84 -> Label: \"Related Grant2\"                           |   Type: Numeric
                - 87 -> Label: \"Grant Status\"                             |   Type: Text - Multiple Choice
                - 93 -> Label: \"Total Funding\"                            |   Type: Text
                - 95 -> Label: \"Parent - Record ID#\"                      |   Type: Numeric
                - 96 -> Label: \"Anticipated Due Date\"                     |   Type: Text - Multiple Choice
        lookup_method:
            - May be better characterized as a query string comparison operator.
            - Must be equal to one of the following values:
                - \"CT\"
                    - Description: Contains either a specific value or the value in another field of the same type.
                    - Applicable field types: Do not use this operator with list-user fields; instead, use HAS.
                - \"XCT\"
                    - Description: Does not contain either a specific value, or the value in another field of the same type.
                    - Applicable field types: Do not use this operator with list-user fields; instead, use XHAS.
                - \"HAS\"
                    - Description: Contains a specific set of users. For each user you are trying to find, you must enter the user's ID, user name, or email address. You can also enter placeholder names. Be sure to surround placeholder names with double quotes. The query parameter must be surrounded by single quotes. Separate users in the list using a semi-colon.
                    - Applicable field types: Used with list-user fields and multi-select text fields only.
                - \"XHAS\"
                    - Description: Does not contain a specific set of users. The query parameter must contain the user's ID, email address, or user name. You can also specify a placeholder name. Placeholder names must be enclosed in double quotes. The entire query parameter must be surrounded by single quotes. Separate users in the list using semi-colons.
                    - Applicable field types: Used with list-user fields and multi-select text fields only.
                - \"EX\"
                    - Description: Is. When specifying values to query from List - User and Multi-select Text fields, enclose the entire query parameter in single quotes. Separate the values you're looking for using semi-colons. When you use a query like 10.ex. where 10 is a user field, ex is going to compare to the textual representation that the builder has configured on field props which is either full name, last name first, or username (which is email unless configured otherwise).
                    - Applicable field types: Is equal to either a specific value, or the value in another field of the same type.
                - \"TV\"
                    - Description: True Value (compares against the underlying foreign key or record ID stored in relationship fields). When you use tv, you are comparing against the unique value of the user which is either the hashed UID like 123456.abcd OR the email address OR the screen name.
                    - Applicable field types: Also used for queries on User fields.
                - \"XTV\"
                    - Description: Not True Value (compares against the underlying foreign key or record ID stored in relationship fields). 
                    - Applicable field types: Also used for queries on User fields.
                - \"XEX\"
                    - Description: Is not. Is not equal to either a specific value, or the value in another field of the same field type.
                    - Applicable field types: When specifying values to query from List - User and Multi-select Text fields, enclose the entire query parameter in single quotes. Separate the values you're looking for using semi-colons.
                - \"SW\"
                    - Description: Starts with
                    - Applicable field types: Starts with either a specific value or the value in another field of the same type.
                - \"XSW\"
                    - Description: Does not start with
                    - Applicable field types: Does not start with either a specific value or the value in another field of the same type.
                - \"BF\"
                    - Description: Is before
                    - Applicable field types: Is before either a specific value or the value in another field of the same type.
                - \"OBF\"
                    - Description: Is on or before a specific date
                    - Applicable field types: Is on or before either a specific date or the value in another date field.
                - \"AF\"
                    - Description: Is after a specific date
                    - Applicable field types: Is after either a specific date or the value in another date field.
                - \"OAF\"
                    - Description: Is on or after a specific date
                    - Applicable field types: Is on or after either a specific date or the value in another date field.
                - \"IR\"
                    - Description: Is in range.
                    - Applicable field types: Use this operator with date fields, to determine whether a particular date falls within particular date range relative to the current date. Learn more about relative date ranges.
                - \"XIR\"
                    - Description: Is not in range.
                    - Applicable field types: Use this operator with date fields, to determine whether a particular date falls within a particular date range relative to the current date.
                - \"LT\"
                    - Description: Is less than
                    - Applicable field types: Is less than either a specific value or the value in another field of the same type.
                - \"LTE\"
                    - Description: Is less than or equal to
                    - Applicable field types: Is less than or equal to either a specific value or the value in another field of the same type.
                - \"GT\"
                    - Description: Is greater than
                    - Applicable field types: Is greater than either a specific value or the value in another field of the same type.
                - \"GTE\"
                    - Description: Is greater than or equal to
                    - Applicable field types: Is greater than or equal to either a specific value or the value in another field of the same type.
        lookup_value:
            - The lookup_value is determined by both the lookup_field_label and the lookup_method.
            - Format as text 
    """
    
    assert lookup_field_label is not None, "Enter column lookup field label value. Lookup field label value is a field id integer that relates to a column in the Quickbase dataset."
    assert lookup_field_label in columns, "The column lookup field label value needs to be included within the selected columns that are being queried by the API call."
    
    assert lookup_method is not None, "Enter a lookup method value. Variable cannot be left blank."
    lookup_method = lookup_method.strip().upper()
    assert lookup_method in ("CT", "XCT", "HAS", "XHAS", "EX", "TV", "XTV", "XEX", "SW", "XSW", "BF", "OBF", "AF", "OAF", "IR", "XIR", "LT", "LTE", "GT", "GTE"), "Verify the input lookup_type value is equal to one of the following: \"CT\", \"XCT\", \"HAS\", \"XHAS\", \"EX\", \"TV\", \"XTV\", \"XEX\", \"SW\", \"XSW\", \"BF\", \"OBF\", \"AF\", \"OAF\", \"IR\", \"XIR\", \"LT\", \"LTE\", \"GT\", \"GTE\""

    # Build POST request.
    url = f"https://api.quickbase.com/v1/records/query"
    headers = {
        "Content-Type": "application/json"
        , "QB-Realm-Hostname": REALM_HOSTNAME_QB
        , "User-Agent": "{User-Agent}"
        , "Authorization": f"QB-USER-TOKEN {API_KEY_QB}"
    }
    parameters = {"appId": f"{APP_ID_TFG_DB}"}
    body = {
        "from": f"{TABLE_ID_GRANTS_CHILDREN_STATE}"
        , "select": columns
        , "where": f"{{{lookup_field_label}.{lookup_method}.{lookup_value}}}"
        , "options": {"top": top, "skip": skip}
    }
    
    # Request data from the Quickbase API using a POST request.
    response = requests.post(
        url=url
        , headers=headers
        , params=parameters
        , json=body
    )
    response_dict = json.loads((response.content).decode('utf-8'))  # Parse the response

    # Format data.
    field_mappings = {
        "1" : "Date Created"
        , "2" : "Date Modified"
        , "3" : "Record ID#"
        , "4" : "Record Owner"
        , "5" : "Last Modified By"
        , "10" : "Grant"
        , "12" : "Related Grant"
        , "13" : "Application Due Date"
        , "14" : "Solicitation Released"
        , "15" : "Rolling Due Date"
        , "16" : "Link to background information"
        , "17" : "Grant - Link to SharePoint Parent Folder"
        , "18" : "Parent"
        , "19" : "Parent - Grant - Topic"
        , "22" : "Related State"
        , "23" : "State Name"
        , "24" : "Experience records"
        , "25" : "Add Experience"
        , "26" : "Grant - Fiscal Year"
        , "27" : "Profile and Summary"
        , "29" : "Topic"
        , "41" : "Related State Department"
        , "64" : "Related Agency"
        , "65" : "State Agency"
        , "66" : "Simple Funding"
        , "67" : "Simple Eligibility"
        , "68" : "Simple Summary"
        , "69" : "Detailed Summary"
        , "70" : "Eligible Applicants"
        , "71" : "Award Range"
        , "72" : "Contacts"
        , "73" : "TFG Notes"
        , "74" : "Matching and Cost Sharing"
        , "75" : "Funding Details"
        , "78" : "Match %"
        , "79" : "Experience records2"
        , "80" : "Add Experience2"
        , "81" : "Application Due Label"
        , "84" : "Related Grant2"
        , "87" : "Grant Status"
        , "93" : "Total Funding"
        , "95" : "Parent - Record ID#"
        , "96" : "Anticipated Due Date"
    }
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
        'data': transformed_data,
        'fields': response_dict.get('fields', []),
        'metadata': response_dict.get('metadata', {})
    }


#%%
#
if __name__ == "__main__":
    mcp.run()