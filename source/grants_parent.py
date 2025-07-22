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
TABLE_ID_GRANTS_PARENT = os.getenv("TABLE_ID_GRANTS_PARENT")


#%%
# Access the data from the "Grants (Parent)" table in Quickbase.
@mcp.tool()
def main(lookup_field_label: int
                  , lookup_method: str
                  , lookup_value: str
                  , columns: list = [3, 6, 9, 10, 15, 16, 21, 22, 23, 35, 42, 44, 45, 46, 53, 54, 55, 56]
                  , top: int = 50
                  , skip: int = 0) -> dict:
    """
    Purpose: Access the TFG experience data within the Quickbase \"Grants (Parent)\" table.
    Required Parameters:
        lookup_field_label:
            - Is a numeric value that corresponds to a data field within the Quickbase database.
            - Ex: 3 has a label of \"Record ID#\", in Quickbase values under label 3 are the values of \"Record ID#\". Those values have a data type of \"Numeric\".
            - Input must be equal to one of the following values:
                - 1 -> Label: \"Date Created\"                                      |   Type: Date / Time
                - 2 -> Label: \"Date Modified\"                                     |   Type: Date / Time
                - 3 -> Label: \"Record ID#\"                                        |   Type: Numeric
                - 4 -> Label: \"Record Owner\"                                      |   Type: User
                - 5 -> Label: \"Last Modified By\"                                  |   Type: User
                - 6 -> Label: \"Parent\"                                            |   Type: Text
                - 7 -> Label: \"Timeline\"                                          |   Type: Report Link
                - 8 -> Label: \"Add Grant\"                                         |   Type: Formula - URL
                - 9 -> Label: \"Related Agency\"                                    |   Type: Text
                - 10 -> Label: \"Related Federal Department\"                       |   Type: Text
                - 11 -> Label: \"Experiences\"                                      |   Type: Report Link
                - 13 -> Label: \"Experience records\"                               |   Type: Report Link
                - 14 -> Label: \"Add Experience\"                                   |   Type: Formula - URL
                - 15 -> Label: \"State Department\"                                 |   Type: Text
                - 16 -> Label: \"State Agency\"                                     |   Type: Text
                - 19 -> Label: \"Grant records2\"                                   |   Type: Report Link
                - 20 -> Label: \"Add Grant3\"                                       |   Type: Formula - URL
                - 21 -> Label: \"Program Summary\"                                  |   Type: Text
                - 22 -> Label: \"Total Funding Awarded\"                            |   Type: Numeric
                - 23 -> Label: \"Total Number of Projects\"                         |   Type: Numeric
                - 26 -> Label: \"Grant Guide/ Topic\"                               |   Type: Multi-select Text
                - 29 -> Label: \"Grant Issue Area records\"                         |   Type: Report Link
                - 30 -> Label: \"Add Grant Issue Area\"                             |   Type: Formula - URL
                - 35 -> Label: \"Hot Grants\"                                       |   Type: Checkbox
                - 36 -> Label: \"Successful Grants\"                                |   Type: Checkbox
                - 37 -> Label: \"Grant records\"                                    |   Type: Report Link
                - 38 -> Label: \"Add Grant2\"                                       |   Type: Formula - URL
                - 39 -> Label: \"Projects\"                                         |   Type: Report Link
                - 40 -> Label: \"Award History records\"                            |   Type: Report Link
                - 41 -> Label: \"Add Award History\"                                |   Type: Formula - URL
                - 42 -> Label: \"Eligible Applicants\"                              |   Type: Text
                - 43 -> Label: \"Related Grant\"                                    |   Type: Related Grant
                - 44 -> Label: \"Grant - Topic\"                                    |   Type: Multi-select Text
                - 45 -> Label: \"Minimum Solicitation Released\"                    |   Type: Date
                - 46 -> Label: \"Maximum Application Due Date\"                     |   Type: Date
                - 47 -> Label: \"Self Report Link\"                                 |   Type: Report Link
                - 48 -> Label: \"Grant records3\"                                   |   Type: Report Link
                - 49 -> Label: \"Add Grant4\"                                       |   Type: Formula - URL
                - 50 -> Label: \"Related State Department\"                         |   Type: Text
                - 51 -> Label: \"Related Agency2\"                                  |   Type: Numeric
                - 52 -> Label: \"Related Agency2 - State Agency\"                   |   Type: Text
                - 53 -> Label: \"Grant Pricing Level\"                              |   Type: Text - Multiple Choice
                - 54 -> Label: \"Maximum Application Due Date (Prev + Current FY)\" |   Type: Date
                - 55 -> Label: \"Maximum TFG ID#\"                                  |   Type: Numeric
                - 56 -> Label: \"Most Recent Grant\"                                |   Type: Multi-select Text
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
        "from": f"{TABLE_ID_GRANTS_PARENT}"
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
        , "6" : "Parent"
        , "7" : "Timeline"
        , "8" : "Add Grant"
        , "9" : "Related Agency"
        , "10" : "Related Federal Department"
        , "11" : "Experiences"
        , "13" : "Experience records"
        , "14" : "Add Experience"
        , "15" : "State Department"
        , "16" : "State Agency"
        , "19" : "Grant records2"
        , "20" : "Add Grant3"
        , "21" : "Program Summary"
        , "22" : "Total Funding Awarded"
        , "23" : "Total Number of Projects"
        , "26" : "Grant Guide/ Topic"
        , "29" : "Grant Issue Area records"
        , "30" : "Add Grant Issue Area"
        , "35" : "Hot Grants"
        , "36" : "Successful Grants"
        , "37" : "Grant records"
        , "38" : "Add Grant2"
        , "39" : "Projects"
        , "40" : "Award History records"
        , "41" : "Add Award History"
        , "42" : "Eligible Applicants"
        , "43" : "Related Grant"
        , "44" : "Grant - Topic"
        , "45" : "Minimum Solicitation Released"
        , "46" : "Maximum Application Due Date"
        , "47" : "Self Report Link"
        , "48" : "Grant records3"
        , "49" : "Add Grant4"
        , "50" : "Related State Department"
        , "51" : "Related Agency2"
        , "52" : "Related Agency2 - State Agency"
        , "53" : "Grant Pricing Level"
        , "54" : "Maximum Application Due Date (Prev + Current FY)"
        , "55" : "Maximum TFG ID#"
        , "56" : "Most Recent Grant"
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