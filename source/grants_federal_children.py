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
TABLE_ID_GRANTS_CHILDREN_FEDERAL = os.getenv("TABLE_ID_GRANTS_CHILDREN_FEDERAL")


#%%
# Access the data from the "Grants (Children) Federal" table in Quickbase.
@mcp.tool()
def main(lookup_field_label: int
                     , lookup_method: str
                     , lookup_value: str
                     , columns: list = [3, 7, 8, 9, 10, 11, 12, 13, 16, 17, 19, 22, 24, 25, 26, 45, 46, 47, 53, 55, 56, 57, 59, 62, 77, 82, 85, 125, 132, 148, 152, 153, 181, 186, 188, 194, 196, 210, 215, 216, 232]
                     , top: int = 50
                     , skip: int = 0) -> dict:
    """
    Purpose: Access the TFG research data within the Quickbase \"Grants (Children) Federal\" table.
    Required Parameters:
        lookup_field_label:
            - Is a numeric value that corresponds to a data field within the Quickbase database.
            - Ex: 3 has a label of \"TFG ID#\", in Quickbase values under label 3 are the values of \"TFG ID#\". Those values have a data type of \"Numeric\".
            - Input must be equal to one of the following values:
                - 1 -> Label:   \"Date Created\"                                                    |   Type: Date/Time
                - 2 -> Label:   \"Date Modified\"                                                   |   Type: Date/Time
                - 3 -> Label:   \"TFG ID#\"                                                         |   Type: Numeric
                - 4 -> Label:   \"TFG People Owner\"                                                |   Type: User
                - 5 -> Label:   \"Last Modified By\"                                                |   Type: User
                - 6 -> Label:   \"Related Agency\"                                                  |   Type: Text
                - 7 -> Label:   \"Federal Department\"                                              |   Type: Text
                - 8 -> Label:   \"Grant\"                                                           |   Type: Text
                - 9 -> Label:   \"Detailed Summary\"                                                |   Type: Text - Multi-line
                - 10 -> Label:  \"Solicitation Released\"                                           |   Type: Date 
                - 11 -> Label:  \"Application Due Date\"                                            |   Type: Date
                - 12 -> Label:  \"Eligible Applicants\"                                             |   Type: Text - Multi-line
                - 13 -> Label:  \"Matching and Cost Sharing\"                                       |   Type: Text - Multi-line
                - 14 -> Label:  \"Minimum and Maximum Award\"                                       |   Type: Text - Multi-line
                - 16 -> Label:  \"Funding Details\"                                                 |   Type: Text - Multi-line
                - 17 -> Label:  \"TFG Notes\"                                                       |   Type: Text - Multi-line
                - 19 -> Label:  \"Rolling Due Date\"                                                |   Type: Checkbox
                - 20 -> Label:  \"Related Federal Department\"                                      |   Type: Text
                - 21 -> Label:  \"Award Information\"                                               |   Type: Text - Multi-line
                - 22 -> Label:  \"NOFA\"                                                            |   Type: File Attachment
                - 23 -> Label:  \"Application\"                                                     |   Type: File Attachment
                - 24 -> Label:  \"Profile and Summary\"                                             |   Type: File Attachment
                - 25 -> Label:  \"Link to background information\"                                  |   Type: URL
                - 26 -> Label:  \"Contacts\"                                                        |   Type: Text - Multi-line
                - 27 -> Label:  \"TFG Client Alert\"                                                |   Type: File Attachment
                - 28 -> Label:  \"Sample Letter of Support\"                                        |   Type: File Attachment
                - 29 -> Label:  \"Formula Funding\"                                                 |   Type: Checkbox
                - 30 -> Label:  \"Grant funding\"                                                   |   Type: Checkbox
                - 31 -> Label:  \"Award File (Upload PDF)\"                                         |   Type: File Attachment
                - 32 -> Label:  \"Other Attachment3\"                                               |   Type: File Attachment
                - 33 -> Label:  \"Other Attachment4\"                                               |   Type: File Attachment
                - 34 -> Label:  \"Other Attachment5\"                                               |   Type: File Attachment
                - 35 -> Label:  \"Pre-NOFA (if applicable)\"                                        |   Type: File Attachment
                - 36 -> Label:  \"Application Due Date Empty?\"                                     |   Type: Formula - Checkbox
                - 37 -> Label:  \"Award List\"                                                      |   Type: File Attachment
                - 39 -> Label:  \"Other Funding\"                                                   |   Type: Checkbox
                - 40 -> Label:  \"TFG Client Alert - Link\"                                         |   Type: URL
                - 41 -> Label:  \"CFDA #\"                                                          |   Type: Text
                - 42 -> Label:  \"Address Letters of Support to:\"                                  |   Type: Text - Multi-line
                - 43 -> Label:  \"Experiences\"                                                     |   Type: Report Link
                - 45 -> Label:  \"Useful Tips\"                                                     |   Type: Text - Multi-line
                - 46 -> Label:  \"Hot Grant\"                                                       |   Type: Checkbox
                - 47 -> Label:  \"Fiscal Year\"                                                     |   Type: Text - Multiple Choice
                - 48 -> Label:  \"Anticipated Award Announcement Date\"                             |   Type: Date
                - 50 -> Label:  \"Solitication Month (for timeline)\"                               |   Type: Text
                - 51 -> Label:  \"Due Date Month (for timeline)\"                                   |   Type: Text
                - 53 -> Label:  \"Match %\"                                                         |   Type: Text - Multiple Choice
                - 55 -> Label:  \"Award Range\"                                                     |   Type: Text
                - 56 -> Label:  \"Total Funding\"                                                   |   Type: Text
                - 57 -> Label:  \"Simple Eligibility\"                                              |   Type: Text - Multi-line
                - 59 -> Label:  \"Simple Summary\"                                                  |   Type: Text - Multi-line
                - 60 -> Label:  \"Award Amount\"                                                    |   Type: Numeric
                - 62 -> Label:  \"Grant Level\"                                                     |   Type: Text - Multiple Choice
                - 65 -> Label:  \"Detailed Eligibility - Summary\"                                  |   Type: Text - Multi-line
                - 74 -> Label:  \"Profile & Summary\"                                               |   Type: File Attachment
                - 75 -> Label:  \"EFP Date\"                                                        |   Type: Date / Time
                - 77 -> Label:  \"Upcoming Grant\"                                                  |   Type: Checkbox
                - 81 -> Label:  \"PS\"                                                              |   Type: File Attachment
                - 82 -> Label:  \"Topic\"                                                           |   Type: Multi-select Text
                - 84 -> Label:  \"Grant Pricing Tier_copy\"                                         |   Type: List - User
                - 85 -> Label:  \"Grant Pricing Level\"                                             |   Type: Text - Multiple Choice
                - 107 -> Label: \"Number of Awards\"                                                |   Type: Numeric
                - 110 -> Label: \"Program History Total Funding\"                                   |   Type: Currency
                - 111 -> Label: \"Year\"                                                            |   Type: Text - Multiple Choice
                - 112 -> Label: \"Program History records\"                                         |   Type: Report Link
                - 113 -> Label: \"Add Program History\"                                             |   Type: Formula - URL
                - 115 -> Label: \"Application Due Date Document Parser\"                            |   Type: Text
                - 118 -> Label: \"RT\"                                                              |   Type: Rich Text
                - 120 -> Label: \"Federal Agency (Pipeline)\"                                       |   Type: Text
                - 121 -> Label: \"Federal Department (Pipeline)\"                                   |   Type: Text
                - 122 -> Label: \"State Department\"                                                |   Type: Text
                - 124 -> Label: \"Related Federal Department Name\"                                 |   Type: Text
                - 125 -> Label: \"Simple Funding\"                                                  |   Type: Text - Multi-line
                - 126 -> Label: \"Add Experience\"                                                  |   Type: Formula - URL
                - 127 -> Label: \"Status\"                                                          |   Type: Text - Multiple Choice
                - 129 -> Label: \"Related Agency2\"                                                 |   Type: Numeric
                - 132 -> Label: \"Federal Agency\"                                                  |   Type: Text
                - 135 -> Label: \"Related Agency3 - Agency Name - Department\"                      |   Type: Text
                - 138 -> Label: \"Agency Table\"                                                    |   Type: Text
                - 139 -> Label: \"State Agency\"                                                    |   Type: Text - Multiple Choice 
                - 140 -> Label: \"Applications Submitted\"                                          |   Type: Numeric
                - 141 -> Label: \"Applications Awarded\"                                            |   Type: Numeric
                - 142 -> Label: \"Overall Funding Requested\"                                       |   Type: Currency
                - 143 -> Label: \"Overall Funding Awarded\"                                         |   Type: Currency
                - 144 -> Label: \"Post Award Notes\"                                                |   Type: Text
                - 145 -> Label: \"Application Due Label\"                                           |   Type: Formula - Text
                - 147 -> Label: \"Simple Summary Test\"                                             |   Type: Text - Multi-line
                - 148 -> Label: \"Parent\"                                                          |   Label: Text
                - 149 -> Label: \"Related Experience\"                                              |   Type: Numeric
                - 151 -> Label: \"Foundation Department\"                                           |   Type: Text
                - 152 -> Label: \"Award URL\"                                                       |   Type: URL
                - 153 -> Label: \"Match Required?\"                                                 |   Type: Checkbox
                - 154 -> Label: \"Parent - Related Federal Department\"                             |   Type: Text
                - 155 -> Label: \"Parent - Related Agency\"                                         |   Type: Text
                - 158 -> Label: \"Grant Duration (in Months)\"                                      |   Type: Formula - Numeric
                - 162 -> Label: \"State Department2 - State Department\"                            |   Type: Text
                - 163 -> Label: \"State Department2 - State Agency\"                                |   Type: Text
                - 164 -> Label: \"Total Number of Projects\"                                        |   Type: Numeric
                - 165 -> Label: \"Total Funding Awarded\"                                           |   Type: Numeric
                - 166 -> Label: \"Parent - State Department\"                                       |   Type: Text
                - 167 -> Label: \"Parent - State Agency\"                                           |   Type: Text
                - 168 -> Label: \"Parent - Program Summary\"                                        |   Type: Text
                - 169 -> Label: \"Parent - Grant Guide/ Topic\"                                     |   Type: Multi-select Text
                - 173 -> Label: \"Experience records\"                                              |   Type: Report Link
                - 174 -> Label: \"Add Experience2\"                                                 |   Type: Formula - URL
                - 177 -> Label: \"Related Parent\"                                                  |   Type: Text
                - 178 -> Label: \"Parent - Hot Grants\"                                             |   Type: Checkbox
                - 180 -> Label: \"Hot Grants - Parent\"                                             |   Type: Checkbox
                - 181 -> Label: \"Successful Grant\"                                                |   Type: Checkbox
                - 182 -> Label: \"Awardee Profile\"                                                 |   Type: Text - Multi-line
                - 183 -> Label: \"Awardee Amount\"                                                  |   Type: Currency
                - 184 -> Label: \"Awardee Year\"                                                    |   Type: Text - Multiple Choice
                - 185 -> Label: \"Awardee Name\"                                                    |   Type: Text
                - 186 -> Label: \"Previous Year Grant in TFG Showcase?\"                            |   Type: Text - Multiple Choice
                - 187 -> Label: \"Successful Grant Aquired\"                                        |   Type: Text - Multiple Choice
                - 188 -> Label: \"Is this program new?\"                                            |   Type: Text - Multiple Choice
                - 190 -> Label: \"Parent records\"                                                  |   Type: Report Link
                - 191 -> Label: \"Add Parent\"                                                      |   Type: Formula - URL
                - 194 -> Label: \"Link to SharePoint Parent Folder\"                                |   Type: URL
                - 195 -> Label: \"Parent - Record ID#\"                                             |   Type: Numeric
                - 196 -> Label: \"Trump Administration\"                                            |   Type: Text - Multi-line
                - 201 -> Label: \"Experience records2\"                                             |   Type: Report Link
                - 202 -> Label: \"Add Experience3\"                                                 |   Type: Formula - URL
                - 203 -> Label: \"Experience records3\"                                             |   Type: Report Link
                - 204 -> Label: \"Add Experience4\"                                                 |   Type: Formula - URL
                - 205 -> Label: \"Does this grant fall under any of the following statuses below?\" |   Type: Text - Multiple Choice
                - 206 -> Label: \"Related State Department\"                                        |   Type: Numeric
                - 208 -> Label: \"Related State Department2\"                                       |   Type: Numeric
                - 209 -> Label: \"Related State Department2 - State Department\"                    |   Type: Text
                - 210 -> Label: \"How was the program impacted by IIJA?\"                           |   Type: Text - Multiple Choice
                - 211 -> Label: \"Is this a California grant?\"                                     |   Type: Text - Multiple Choice
                - 212 -> Label: \"Related State Agency\"                                            |   Type: Numeric
                - 213 -> Label: \"State Agency2\"                                                   |   Type: Text
                - 215 -> Label: \"How was the program impacted by IRA?\"                            |   Type: Text - Multiple Choice
                - 216 -> Label: \"How was the program impacted by CHIPS Act?\"                      |   Type: Text - Multiple Choice
                - 217 -> Label: \"Grant records\"                                                   |   Type: Report Link
                - 218 -> Label: \"Add Grant\"                                                       |   Type: Formula - URL
                - 223 -> Label: \"State Agency2 (ref)\"                                             |   Type: Text
                - 230 -> Label: \"*Related Federal Department\"                                     |   Type: Text
                - 231 -> Label: \"*Federal Agency\"                                                 |   Type: Text
                - 232 -> Label: \"Grant Status\"                                                    |   Type: Text - Multiple Choice
                - 233 -> Label: \"Anticipated Due Date\"                                            |   Type: Text - Multiple Choic
                - 238 -> Label: \"Parent - Maximum TFG ID#\"                                        |   Type: Numeric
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
    Optional Parameters:
            columns:
                - Takes an input of a list of integers.
                - Ex: [3, 7, 8, 232]
                    - This input would cause the program to only query for \"TFG ID#\", \"Grant\", \"Federal Department\", and \"Grant Status\".
            top:
                - Takes an input integer.
                - Number of results will be capped at input number.
            skip:
                - Takes an input integer.
                - Will skip the top x records retrieved from the API call.
    Additional information:
        Sample queries:
            - Queries are made from all three parameters -> {lookup_field_label}.{lookup_method}.{lookup_value}
            - To query a particular field and exclude a string:
                - Ex: {'7'.XCT.'Fred'}
            - To query any field for a date:
                - Ex: {'0'.OAF.'3/31/01'}
            - To query for records owned by the current user:
                - {'4'.TV.'_curuser_'}
            - To query for records modified by the current user:
                - {'5'.TV.'_curuser_'}
        Querying on Dates and Times:
            - You can query on dates (yyyy-MM-dd) or on times in milliseconds, but you cannot query on date-time values in the standard "yyyy-MM-dd hh:mm:ss" format.
        Special Matching Values in a Query String:
            - Certain field types use special values with a given comparison operator. For example, you may want to query on a Checkbox field. You may want all records where a Checkbox is either checked or not. In cases like this, you can use special matching values in your query string to return records with the value you want.
            - Checkbox: 1 or 0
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
        "from": f"{TABLE_ID_GRANTS_CHILDREN_FEDERAL}"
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
        "1": "Date Created"
        , "2": "Date Modified"
        , "3": "TFG ID#"
        , "4": "TFG People Owner"
        , "5": "Last Modified By"
        , "6": "Related Agency"
        , "7": "Federal Department"
        , "8": "Grant"
        , "9": "Detailed Summary"
        , "10": "Solicitation Released"
        , "11": "Application Due Date"
        , "12": "Eligible Applicants"
        , "13": "Matching and Cost Sharing"
        , "14": "Minimum and Maximum Award"
        , "16": "Funding Details"
        , "17": "TFG Notes"
        , "19": "Rolling Due Date"
        , "20": "Related Federal Department"
        , "21": "Award Information"
        , "22": "NOFA"
        , "23": "Application"
        , "24": "Profile and Summary"
        , "25": "Link to background information"
        , "26": "Contacts"
        , "27": "TFG Client Alert"
        , "28": "Sample Letter of Support"
        , "29": "Formula Funding"
        , "30": "Grant funding"
        , "31": "Award File (Upload PDF)"
        , "32": "Other Attachment3"
        , "33": "Other Attachment4"
        , "34": "Other Attachment5"
        , "35": "Pre-NOFA (if applicable)"
        , "36": "Application Due Date Empty?"
        , "37": "Award List"
        , "39": "Other Funding"
        , "40": "TFG Client Alert - Link"
        , "41": "CFDA #"
        , "42": "Address Letters of Support to:"
        , "43": "Experiences"
        , "45": "Useful Tips"
        , "46": "Hot Grant"
        , "47": "Fiscal Year"
        , "48": "Anticipated Award Announcement Date"
        , "50": "Solitication Month (for timeline)"
        , "51": "Due Date Month (for timeline)"
        , "53": "Match %"
        , "55": "Award Range"
        , "56": "Total Funding"
        , "57": "Simple Eligibility"
        , "59": "Simple Summary"
        , "60": "Award Amount"
        , "62": "Grant Level"
        , "65": "Detailed Eligibility - Summary"
        , "74": "Profile & Summary"
        , "75": "EFP Date"
        , "77": "Upcoming Grant"
        , "81": "PS"
        , "82": "Topic"
        , "84": "Grant Pricing Tier_copy"
        , "85": "Grant Pricing Level"
        , "107": "Number of Awards"
        , "110": "Program History Total Funding"
        , "111": "Year"
        , "112": "Program History records"
        , "113": "Add Program History"
        , "115": "Application Due Date Document Parser"
        , "118": "RT"
        , "120": "Federal Agency (Pipeline)"
        , "121": "Federal Department (Pipeline)"
        , "122": "State Department"
        , "124": "Related Federal Department Name"
        , "125": "Simple Funding"
        , "126": "Add Experience"
        , "127": "Status"
        , "129": "Related Agency2"
        , "132": "Federal Agency"
        , "135": "Related Agency3 - Agency Name - Department"
        , "138": "Agency Table"
        , "139": "State Agency"
        , "140": "Applications Submitted"
        , "141": "Applications Awarded"
        , "142": "Overall Funding Requested"
        , "143": "Overall Funding Awarded"
        , "144": "Post Award Notes"
        , "145": "Application Due Label"
        , "147": "Simple Summary Test"
        , "148": "Parent"
        , "149": "Related Experience"
        , "151": "Foundation Department"
        , "152": "Award URL"
        , "153": "Match Required?"
        , "154": "Parent - Related Federal Department"
        , "155": "Parent - Related Agency"
        , "158": "Grant Duration (in Months)"
        , "162": "State Department2 - State Department"
        , "163": "State Department2 - State Agency"
        , "164": "Total Number of Projects"
        , "165": "Total Funding Awarded"
        , "166": "Parent - State Department"
        , "167": "Parent - State Agency"
        , "168": "Parent - Program Summary"
        , "169": "Parent - Grant Guide/ Topic"
        , "173": "Experience records"
        , "174": "Add Experience2"
        , "177": "Related Parent"
        , "178": "Parent - Hot Grants"
        , "180": "Hot Grants - Parent"
        , "181": "Successful Grant"
        , "182": "Awardee Profile"
        , "183": "Awardee Amount"
        , "184": "Awardee Year"
        , "185": "Awardee Name"
        , "186": "Previous Year Grant in TFG Showcase?"
        , "187": "Successful Grant Aquired"
        , "188": "Is this program new?"
        , "190": "Parent records"
        , "191": "Add Parent"
        , "194": "Link to SharePoint Parent Folder"
        , "195": "Parent - Record ID#"
        , "196": "Trump Administration"
        , "201": "Experience records2"
        , "202": "Add Experience3"
        , "203": "Experience records3"
        , "204": "Add Experience4"
        , "205": "Does this grant fall under any of the following statuses below?"
        , "206": "Related State Department"
        , "208": "Related State Department2"
        , "209": "Related State Department2 - State Department"
        , "210": "How was the program impacted by IIJA?"
        , "211": "Is this a California grant?"
        , "212": "Related State Agency"
        , "213": "State Agency2"
        , "215": "How was the program impacted by IRA?"
        , "216": "How was the program impacted by CHIPS Act?"
        , "217": "Grant records"
        , "218": "Add Grant"
        , "223": "State Agency2 (ref)"
        , "230": "*Related Federal Department"
        , "231": "*Federal Agency"
        , "232": "Grant Status"
        , "233": "Anticipated Due Date"
        , "238": "Parent - Maximum TFG ID#"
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