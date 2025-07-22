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
TABLE_ID_EXPERIENCES = os.getenv("TABLE_ID_EXPERIENCES")


#%%
# Access the data from the "Experiences" table in Quickbase.
@mcp.tool()
def main(lookup_field_label: int
                , lookup_method: str
                , lookup_value: str
                , columns: list = [3, 97, 98, 99, 100, 139, 157, 160, 162, 173, 174, 232]
                , top: int = 50
                , skip: int = 0) -> dict:
    """
    Purpose: Access the TFG experience data within the Quickbase \"Experiences\" table.
    Required Parameters:
        lookup_field_label:
            - Is a numeric value that corresponds to a data field within the Quickbase database.
            - Ex: 3 has a label of \"TFG People ID#\", in Quickbase values under label 3 are the values of \"TFG People ID#\". Those values have a data type of \"Numeric\".
            - Input must be equal to one of the following values:
                - 1 -> Label:   \"Date Created\"                                            |   Type: Date / Time
                - 2 -> Label:   \"Date Modified\"                                           |   Type: Date / Time
                - 3 -> Label:   \"TFG People ID#\"                                          |   Type: Numeric
                - 4 -> Label:   \"TFG People Owner\"                                        |   Type: User
                - 5 -> Label:   \"Last Modified By\"                                        |   Type: User
                - 12 -> Label:  \"Results\"                                                 |   Type: Text - Multi-line
                - 23 -> Label:  \"Agency - Jurisdiction\"                                   |   Type: Text
                - 34 -> Label:  \"Excel Row #\"                                             |   Type: Numeric
                - 53 -> Label:  \"Agency\"                                                  |   Type: Text
                - 64 -> Label:  \"Earmark request Status\"                                  |   Type: Report Link
                - 65 -> Label:  \"Add Earmark request Status\"                              |   Type: Formula - URL
                - 66 -> Label:  \"Federal Department\"                                      |   Type: Text
                - 69 -> Label:  \"Issue Description\"                                       |   Type: Text - Multi-line
                - 70 -> Label:  \"Process\"                                                 |   Type: Text - Multi-line
                - 71 -> Label:  \"Results (Internal)\"                                      |   Type: Text - Multi-line
                - 72 -> Label:  \"Results (Publishable)\"                                   |   Type: Text - Multi-line
                - 73 -> Label:  \"Level of Contact\"                                        |   Type: Text - Multiple Choice
                - 79 -> Label:  \"ItFunding\"                                               |   Type: Checkbox
                - 81 -> Label:  \"ItPolicy/ Legislative\"                                   |   Type: Checkbox
                - 82 -> Label:  \"Related Pratice Area\"                                    |   Type: Multi-select Text
                - 85 -> Label:  \"Organizations\"                                           |   Type: Report Link
                - 86 -> Label:  \"Add Organization\"                                        |   Type: Formula - URL
                - 93 -> Label:  \"Related Orgs-Project\"                                    |   Type: Numeric
                - 94 -> Label:  \"Orgs-Project - Related Organization\"                     |   Type: Text
                - 95 -> Label:  \"Orgs-Project - Project Name\"                             |   Type: Text
                - 96 -> Label:  \"Orgs-Project - Related Project\"                          |   Type: Numeric
                - 97 -> Label:  \"Related Project\"                                         |   Type: Numeric
                - 98 -> Label:  \"Project Name\"                                            |   Type: Text
                - 99 -> Label:  \"Project - Related Organization\"                          |   Type: Text
                - 100 -> Label: \"Related Organization\"                                    |   Type: Text
                - 106 -> Label: \"Funding Total House\"                                     |   Type: Currency
                - 107 -> Label: \"Funding Total Senate\"                                    |   Type: Currency
                - 108 -> Label: \"Funding Total Conference\"                                |   Type: Currency
                - 109 -> Label: \"Related Bill Title\"                                      |   Type: Numeric
                - 110 -> Label: \"Bill Title\"                                              |   Type: Text
                - 111 -> Label: \"Related Legislation\"                                     |   Type: Numeric
                - 112 -> Label: \"Legislation - Bill Title\"                                |   Type: Text
                - 113 -> Label: \"Legislation - Congress Number\"                           |   Type: Numeric
                - 114 -> Label: \"Legislation - Calendar Year\"                             |   Type: Text - Multiple Choice
                - 116 -> Label: \"Legislation - Congress Number and CYear\"                 |   Type: Text
                - 119 -> Label: \"Earmark request requests\"                                |   Type: Report Link
                - 120 -> Label: \"Add Earmark request\"                                     |   Type: Formula - URL
                - 122 -> Label: \"paEconomic Development\"                                  |   Type: Checkbox
                - 123 -> Label: \"paEducation\"                                             |   Type: Checkbox
                - 124 -> Label: \"paEnergy\"                                                |   Type: Checkbox
                - 126 -> Label: \"paHealth Care & Social Services\"                         |   Type: Checkbox
                - 127 -> Label: \"paDisaster Preparedness and Response\"                    |   Type: Checkbox
                - 128 -> Label: \"paPublic Safety - Courts\"                                |   Type: Checkbox
                - 129 -> Label: \"paCommunity Development\"                                 |   Type: Checkbox
                - 130 -> Label: \"paTransportation\"                                        |   Type: Checkbox
                - 131 -> Label: \"paWater Resources\"                                       |   Type: Checkbox
                - 132 -> Label: \"paOther\"                                                 |   Type: Checkbox
                - 139 -> Label: \"Related Federal Department\"                              |   Type: Text
                - 140 -> Label: \"Federal Department - Description\"                        |   Type: Text
                - 141 -> Label: \"Federal Department - Department\"                         |   Type: Text
                - 142 -> Label: \"svcFunding (Appropriations & Authorizations)\"            |   Type: Checkbox
                - 144 -> Label: \"svcCoalition Building & Management\"                      |   Type: Checkbox
                - 145 -> Label: \"svcConsulting\"                                           |   Type: Checkbox
                - 146 -> Label: \"svcGrants\"                                               |   Type: Checkbox
                - 147 -> Label: \"svcAdvocacy Training & Fly-Ins\"                          |   Type: Checkbox
                - 148 -> Label: \"svcLegislative Tracking & Reporting\"                     |   Type: Checkbox
                - 149 -> Label: \"svcLegislative Policy\"                                   |   Type: Checkbox
                - 150 -> Label: \"svcAdministration Policy/Regulation\"                     |   Type: Checkbox
                - 154 -> Label: \"Related Funding Account\"                                 |   Type: Numeric
                - 155 -> Label: \"Funding Account - Account Title\"                         |   Type: Text
                - 156 -> Label: \"Client Request Amount\"                                   |   Type: Currency
                - 157 -> Label: \"Short description of task\"                               |   Type: Text - Multi-line
                - 160 -> Label: \"Success\"                                                 |   Type: Checkbox
                - 161 -> Label: \"Calendar Year\"                                           |   Type: Text - Multiple Choice
                - 162 -> Label: \"Fiscal Year\"                                             |   Type: Text - Multiple Choice
                - 163 -> Label: \"Agency - Federal Department\"                             |   Type: Text
                - 164 -> Label: \"Agency Name\"                                             |   Type: Text
                - 165 -> Label: \"ItGrants\"                                                |   Type: Checkbox
                - 166 -> Label: \"Appropriating bill\"                                      |   Type: Checkbox
                - 167 -> Label: \"Authorizing bill\"                                        |   Type: Checkbox
                - 168 -> Label: \"Local Match Amount\"                                      |   Type: Currency
                - 170 -> Label: \"Grant - Application Due Date\"                            |   Type: Date
                - 171 -> Label: \"Grant - CFDA #\"                                          |   Type: Text
                - 173 -> Label: \"Grant Request\"                                           |   Type: Currency
                - 174 -> Label: \"Grant Amount\"                                            |   Type: Currency
                - 175 -> Label: \"Related Elected Official\"                                |   Type: Numeric
                - 176 -> Label: \"Elected Official - Last Name\"                            |   Type: Text
                - 177 -> Label: \"Elected Official - First Name\"                           |   Type: Text
                - 178 -> Label: \"Elected Official - Title\"                                |   Type: Text
                - 179 -> Label: \"Next steps\"                                              |   Type: Text - Multi-line
                - 183 -> Label: \"Contacts\"                                                |   Type: Report Link
                - 184 -> Label: \"Add Contact\"                                             |   Type: Formula - URL
                - 185 -> Label: \"paHousing & Homlessness\"                                 |   Type: Checkbox
                - 187 -> Label: \"paEnvironment and Sustainability\"                        |   Type: Checkbox
                - 188 -> Label: \"Events and Logistics\"                                    |   Type: Checkbox
                - 189 -> Label: \"Advocacy Training & Fly-ins\"                             |   Type: Checkbox
                - 190 -> Label: \"Federal Public Sector Business Development\"              |   Type: Checkbox
                - 192 -> Label: \"paFlood Issues\"                                          |   Type: Checkbox
                - 193 -> Label: \"paTax Issues\"                                            |   Type: Checkbox
                - 194 -> Label: \"paLabor\"                                                 |   Type: Checkbox
                - 195 -> Label: \"Related Agency\"                                          |   Type: Text
                - 198 -> Label: \"Project - Related Organization_copy\"                     |   Type: Text
                - 201 -> Label: \"Related TFG People - Primary\"                            |   Type: Text
                - 205 -> Label: \"Related Contract\"                                        |   Type: Numeric
                - 208 -> Label: \"Related TFG People - Secondary\"                          |   Type: Text
                - 210 -> Label: \"Related TFG People\"                                      |   Type: Text
                - 211 -> Label: \"TFG People - User Name - Primary\"                        |   Type: User
                - 212 -> Label: \"TFG People - User Name - Secondary\"                      |   Type: User
                - 213 -> Label: \"Marketing write-up\"                                      |   Type: Text
                - 214 -> Label: \"Grants\"                                                  |   Type: Checkbox
                - 215 -> Label: \"Advocacy2\"                                               |   Type: Checkbox
                - 216 -> Label: \"Consulting\"                                              |   Type: Checkbox
                - 217 -> Label: \"TFG Service Area\"                                        |   Type: Text - Multiple Choice
                - 218 -> Label: \"Use for Marketing?\"                                      |   Type: Checkbox
                - 219 -> Label: \"paBroadband and Telecommunications\"                      |   Type: Checkbox
                - 220 -> Label: \"paCoronavirus\"                                           |   Type: Checkbox
                - 221 -> Label: \"Work Start Date\"                                         |   Type: Date
                - 222 -> Label: \"Work Close Date\"                                         |   Type: Date
                - 223 -> Label: \"Advocacy\"                                                |   Type: Checkbox
                - 224 -> Label: \"Needs Assessment/Strategic Funding Plan\"                 |   Type: Checkbox
                - 225 -> Label: \"Sample Successful Grant Application\"                     |   Type: Checkbox
                - 226 -> Label: \"Grant Strategic Advice\"                                  |   Type: Checkbox
                - 227 -> Label: \"Grant Notification\"                                      |   Type: Checkbox
                - 228 -> Label: \"Custom Grant Research\"                                   |   Type: Checkbox
                - 229 -> Label: \"Grant Review\"                                            |   Type: Checkbox
                - 230 -> Label: \"Grant Writing\"                                           |   Type: Checkbox
                - 231 -> Label: \"Grant Training/Webinar\"                                  |   Type: Checkbox
                - 232 -> Label: \"Grant or Loan\"                                           |   Type: Text
                - 233 -> Label: \"General Grant Guide\"                                     |   Type: Checkbox
                - 244 -> Label: \"Tertiary TFG Staff\"                                      |   Type: Text - Multiple Choice
                - 245 -> Label: \"Copy of TFG People - User Name - Secondary\"              |   Type: User
                - 246 -> Label: \"Fire\"                                                    |   Type: Checkbox
                - 247 -> Label: \"Authorization/Appropriation\"                             |   Type: Text - Multiple Choice
                - 248 -> Label: \"Post Award Management\"                                   |   Type: Checkbox
                - 249 -> Label: \"Link to Work Product\"                                    |   Type: URL
                - 252 -> Label: \"Contract Short Title\"                                    |   Type: Text
                - 254 -> Label: \"Quaternary TFG Staff\"                                    |   Type: Text - Multiple Choice
                - 255 -> Label: \"State Department\"                                        |   Type: Text - Multiple Choice
                - 258 -> Label: \"Related TFG People - Primary - User Name\"                |   Type: User
                - 259 -> Label: \"Related TFG People - Primary - Full Name\"                |   Type: Text
                - 260 -> Label: \"Legislation - Fiscal Year\"                               |   Type: Text - Multiple Choice
                - 261 -> Label: \"Experiences - Related Federal Department\"                |   Type: Text
                - 269 -> Label: \"Agency2\"                                                 |   Type: Text
                - 270 -> Label: \"Experiences - Related Federal Department - Department\"   |   Type: Text
                - 272 -> Label: \"Legislation Fiscal Year\"                                 |   Type: Text - Multiple Choice
                - 273 -> Label: \"Related Agency2\"                                         |   Type: Text
                - 274 -> Label: \"Related Agency2 - Federal Department - Department\"       |   Type: Text
                - 275 -> Label: \"Related Agency3\"                                         |   Type: Text
                - 278 -> Label: \"paAirports\"                                              |   Type: Checkbox
                - 279 -> Label: \"paHistoric Preservation\"                                 |   Type: Checkbox
                - 280 -> Label: \"paLibrary & Museums\"                                     |   Type: Checkbox
                - 281 -> Label: \"paParks & Recreation\"                                    |   Type: Checkbox
                - 282 -> Label: \"paPublic Safety - Fire\"                                  |   Type: Checkbox
                - 283 -> Label: \"paPublic Safety - Police\"                                |   Type: Checkbox
                - 284 -> Label: \"paRural Development\"                                     |   Type: Checkbox
                - 285 -> Label: \"paTransit\"                                               |   Type: Checkbox
                - 286 -> Label: \"paWorkforce Development\"                                 |   Type: Checkbox
                - 287 -> Label: \"Grant Debrief\"                                           |   Type: Checkbox
                - 288 -> Label: \"Primary and Secondary User\"                              |   Type: Formula - List - User
                - 289 -> Label: \"Grant - Parent\"                                          |   Type: Text
                - 291 -> Label: \"Related Grant\"                                           |   Type: Numeric
                - 302 -> Label: \"Related Parent\"                                          |   Type: Text
                - 303 -> Label: \"Parent - Related Agency\"                                 |   Type: Text
                - 304 -> Label: \"Related Grant - State\"                                   |   Type: Numeric
                - 305 -> Label: \"Grant or Loan - States\"                                  |   Type: Text
                - 306 -> Label: \"Grant - Parent - State Department\"                       |   Type: Text
                - 307 -> Label: \"State Grant\"                                             |   Type: Numeric
                - 308 -> Label: \"State Gran Reference\"                                    |   Type: Text
                - 309 -> Label: \"Grant - Related Parent\"                                  |   Type: Text
                - 310 -> Label: \"Related Parctice\"                                        |   Type: Multi-select Text
                - 311 -> Label: \"Serivices\"                                               |   Type: Multi-select Text
                - 314 -> Label: \"Service records\"                                         |   Type: Report Link
                - 315 -> Label: \"Add Service\"                                             |   Type: Formula - URL
                - 316 -> Label: \"Related State\"                                           |   Type: Text
                - 318 -> Label: \"State\"                                                   |   Type: Text
                - 319 -> Label: \"RFP\"                                                     |   Type: Checkbox
                - 320 -> Label: \"Grant Advocacy\"                                          |   Type: Checkbox
                - 321 -> Label: \"Appropriation records\"                                   |   Type: Report Link
                - 322 -> Label: \"Add Appropriation\"                                       |   Type: Formula - URL
                - 323 -> Label: \"Project Withdrawn\"                                       |   Type: Checkbox
                - 324 -> Label: \"Related Bill\"                                            |   Type: Numeric
                - 325 -> Label: \"Bill\"                                                    |   Type: Text
                - 326 -> Label: \"Related Appropriation\"                                   |   Type: Numeric
                - 327 -> Label: \"Appropriation - Account\"                                 |   Type: Text
                - 328 -> Label: \"Other Client Experiences\"                                |   Type: Checkbox
                - 329 -> Label: \"Related Experience\"                                      |   Type: Numeric
                - 331 -> Label: \"Experience - Description\"                                |   Type: Text - Multi-line
                - 335 -> Label: \"Experience - Calendar Year\"                              |   Type: Text - Multiple Choice
                - 337 -> Label: \"House Bill Amount\"                                       |   Type: Currency
                - 338 -> Label: \"House Sponsor 1 (Last Name only)\"                        |   Type: Text - Multiple Choice
                - 339 -> Label: \"House Member 1 Request\"                                  |   Type: Currency
                - 343 -> Label: \"Appropriation - House Sponsor 1 (Last Name only)\"        |   Type: Text
                - 344 -> Label: \"Appropriation - House Member 1 Request\"                  |   Type: Currency
                - 345 -> Label: \"Appropriation - House Sponsor 2 (Last Name only)\"        |   Type: Text
                - 347 -> Label: \"State Grant - Federal Agency\"                            |   Type: Text
                - 348 -> Label: \"Related Grant2\"                                          |   Type: Numeric
                - 350 -> Label: \"Federal Agency\"                                          |   Type: Text - Multiple Choice
                - 351 -> Label: \"Related Grant3\"                                          |   Type: Numeric
                - 352 -> Label: \"Foundation Department\"                                   |   Type: Text - Multiple Choice
                - 353 -> Label: \"Related Grant4\"                                          |   Type: Numeric
                - 354 -> Label: \"State Agency\"                                            |   Type: Text - Multiple Choice
                - 357 -> Label: \"Authorizations\"                                          |   Type: Checkbox
                - 358 -> Label: \"House Sponsor 3 (Last Name)\"                             |   Type: Text
                - 359 -> Label: \"House Member 3 Request\"                                  |   Type: Currency
                - 360 -> Label: \"House Memeber 2 Request\"                                 |   Type: Currency
                - 361 -> Label: \"House Bill Amount2\"                                      |   Type: Currency
                - 362 -> Label: \"Senate Client Request\"                                   |   Type: Currency
                - 363 -> Label: \"Senate Bill Amount\"                                      |   Type: Currency
                - 364 -> Label: \"Conference Amount\"                                       |   Type: Currency
                - 365 -> Label: \"NICRA\"                                                   |   Type: Checkbox
                - 366 -> Label: \"Elected Official 2 - Last Name\"                          |   Type: Text
                - 367 -> Label: \"Elected Official 3 - Last Name\"                          |   Type: Text
                - 374 -> Label: \"Related Grant5\"                                          |   Type: Numeric
                - 375 -> Label: \"Related Grant5 - Related State Department\"               |   Type: Numeric
                - 376 -> Label: \"Related Grant5 - Related State Agency\"                   |   Type: Numeric
                - 377 -> Label: \"Related Agency4\"                                         |   Type: Numeric
                - 378 -> Label: \"Related Agency4 - State Agency\"                          |   Type: Text
                - 379 -> Label: \"Related State Department\"                                |   Type: Text
                - 380 -> Label: \"Related Grant6\"                                          |   Type: Numeric
                - 381 -> Label: \"Related Grant6 - Grant\"                                  |   Type: Text
                - 382 -> Label: \"Grant - Parent - Record ID#\"                             |   Type: Numeric
                - 384 -> Label: \"Status\"                                                  |   Type: Text - Multiple Choice
                - 385 -> Label: \"General Post Award Management\"                           |   Type: Checkbox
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
        "from": f"{TABLE_ID_EXPERIENCES}"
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
        , "3" : "TFG People ID#"
        , "4" : "TFG People Owner"
        , "5" : "Last Modified By"
        , "12" : "Results"
        , "23" : "Agency - Jurisdiction"
        , "34" : "Excel Row #"
        , "53" : "Agency"
        , "64" : "Earmark request Status"
        , "65" : "Add Earmark request Status"
        , "66" : "Federal Department"
        , "69" : "Issue Description"
        , "70" : "Process"
        , "71" : "Results (Internal)"
        , "72" : "Results (Publishable)"
        , "73" : "Level of Contact"
        , "79" : "ItFunding"
        , "81" : "ItPolicy/ Legislative"
        , "82" : "Related Pratice Area"
        , "85" : "Organizations"
        , "86" : "Add Organization"
        , "93" : "Related Orgs-Project"
        , "94" : "Orgs-Project - Related Organization"
        , "95" : "Orgs-Project - Project Name"
        , "96" : "Orgs-Project - Related Project"
        , "97" : "Related Project"
        , "98" : "Project Name"
        , "99" : "Project - Related Organization"
        , "100" : "Related Organization"
        , "106" : "Funding Total House"
        , "107" : "Funding Total Senate"
        , "108" : "Funding Total Conference"
        , "109" : "Related Bill Title"
        , "110" : "Bill Title"
        , "111" : "Related Legislation"
        , "112" : "Legislation - Bill Title"
        , "113" : "Legislation - Congress Number"
        , "114" : "Legislation - Calendar Year"
        , "116" : "Legislation - Congress Number and CYear"
        , "119" : "Earmark request requests"
        , "120" : "Add Earmark request"
        , "122" : "paEconomic Development"
        , "123" : "paEducation"
        , "124" : "paEnergy"
        , "126" : "paHealth Care & Social Services"
        , "127" : "paDisaster Preparedness and Response"
        , "128" : "paPublic Safety - Courts"
        , "129" : "paCommunity Development"
        , "130" : "paTransportation"
        , "131" : "paWater Resources"
        , "132" : "paOther"
        , "139" : "Related Federal Department"
        , "140" : "Federal Department - Description"
        , "141" : "Federal Department - Department"
        , "142" : "svcFunding (Appropriations & Authorizations)"
        , "144" : "svcCoalition Building & Management"
        , "145" : "svcConsulting"
        , "146" : "svcGrants"
        , "147" : "svcAdvocacy Training & Fly-Ins"
        , "148" : "svcLegislative Tracking & Reporting"
        , "149" : "svcLegislative Policy"
        , "150" : "svcAdministration Policy/Regulation"
        , "154" : "Related Funding Account"
        , "155" : "Funding Account - Account Title"
        , "156" : "Client Request Amount"
        , "157" : "Short description of task"
        , "160" : "Success"
        , "161" : "Calendar Year"
        , "162" : "Fiscal Year"
        , "163" : "Agency - Federal Department"
        , "164" : "Agency Name"
        , "165" : "ItGrants"
        , "166" : "Appropriating bill"
        , "167" : "Authorizing bill"
        , "168" : "Local Match Amount"
        , "170" : "Grant - Application Due Date"
        , "171" : "Grant - CFDA #"
        , "173" : "Grant Request"
        , "174" : "Grant Amount"
        , "175" : "Related Elected Official"
        , "176" : "Elected Official - Last Name"
        , "177" : "Elected Official - First Name"
        , "178" : "Elected Official - Title"
        , "179" : "Next steps"
        , "183" : "Contacts"
        , "184" : "Add Contact"
        , "185" : "paHousing & Homlessness"
        , "187" : "paEnvironment and Sustainability"
        , "188" : "Events and Logistics"
        , "189" : "Advocacy Training & Fly-ins"
        , "190" : "Federal Public Sector Business Development"
        , "192" : "paFlood Issues"
        , "193" : "paTax Issues"
        , "194" : "paLabor"
        , "195" : "Related Agency"
        , "198" : "Project - Related Organization_copy"
        , "201" : "Related TFG People - Primary"
        , "205" : "Related Contract"
        , "208" : "Related TFG People - Secondary"
        , "210" : "Related TFG People"
        , "211" : "TFG People - User Name - Primary"
        , "212" : "TFG People - User Name - Secondary"
        , "213" : "Marketing write-up"
        , "214" : "Grants"
        , "215" : "Advocacy2"
        , "216" : "Consulting"
        , "217" : "TFG Service Area"
        , "218" : "Use for Marketing?"
        , "219" : "paBroadband and Telecommunications"
        , "220" : "paCoronavirus"
        , "221" : "Work Start Date"
        , "222" : "Work Close Date"
        , "223" : "Advocacy"
        , "224" : "Needs Assessment/Strategic Funding Plan"
        , "225" : "Sample Successful Grant Application"
        , "226" : "Grant Strategic Advice"
        , "227" : "Grant Notification"
        , "228" : "Custom Grant Research"
        , "229" : "Grant Review"
        , "230" : "Grant Writing"
        , "231" : "Grant Training/Webinar"
        , "232" : "Grant or Loan"
        , "233" : "General Grant Guide"
        , "244" : "Tertiary TFG Staff"
        , "245" : "Copy of TFG People - User Name - Secondary"
        , "246" : "Fire"
        , "247" : "Authorization/Appropriation"
        , "248" : "Post Award Management"
        , "249" : "Link to Work Product"
        , "252" : "Contract Short Title"
        , "254" : "Quaternary TFG Staff"
        , "255" : "State Department"
        , "258" : "Related TFG People - Primary - User Name"
        , "259" : "Related TFG People - Primary - Full Name"
        , "260" : "Legislation - Fiscal Year"
        , "261" : "Experiences - Related Federal Department"
        , "269" : "Agency2"
        , "270" : "Experiences - Related Federal Department - Department"
        , "272" : "Legislation Fiscal Year"
        , "273" : "Related Agency2"
        , "274" : "Related Agency2 - Federal Department - Department"
        , "275" : "Related Agency3"
        , "278" : "paAirports"
        , "279" : "paHistoric Preservation"
        , "280" : "paLibrary & Museums"
        , "281" : "paParks & Recreation"
        , "282" : "paPublic Safety - Fire"
        , "283" : "paPublic Safety - Police"
        , "284" : "paRural Development"
        , "285" : "paTransit"
        , "286" : "paWorkforce Development"
        , "287" : "Grant Debrief"
        , "288" : "Primary and Secondary User"
        , "289" : "Grant - Parent"
        , "291" : "Related Grant"
        , "302" : "Related Parent"
        , "303" : "Parent - Related Agency"
        , "304" : "Related Grant - State"
        , "305" : "Grant or Loan - States"
        , "306" : "Grant - Parent - State Department"
        , "307" : "State Grant"
        , "308" : "State Gran Reference"
        , "309" : "Grant - Related Parent"
        , "310" : "Related Parctice"
        , "311" : "Serivices"
        , "314" : "Service records"
        , "315" : "Add Service"
        , "316" : "Related State"
        , "318" : "State"
        , "319" : "RFP"
        , "320" : "Grant Advocacy"
        , "321" : "Appropriation records"
        , "322" : "Add Appropriation"
        , "323" : "Project Withdrawn"
        , "324" : "Related Bill"
        , "325" : "Bill"
        , "326" : "Related Appropriation"
        , "327" : "Appropriation - Account"
        , "328" : "Other Client Experiences"
        , "329" : "Related Experience"
        , "331" : "Experience - Description"
        , "335" : "Experience - Calendar Year"
        , "337" : "House Bill Amount"
        , "338" : "House Sponsor 1 (Last Name only)"
        , "339" : "House Member 1 Request"
        , "343" : "Appropriation - House Sponsor 1 (Last Name only)"
        , "344" : "Appropriation - House Member 1 Request"
        , "345" : "Appropriation - House Sponsor 2 (Last Name only)"
        , "347" : "State Grant - Federal Agency"
        , "348" : "Related Grant2"
        , "350" : "Federal Agency"
        , "351" : "Related Grant3"
        , "352" : "Foundation Department"
        , "353" : "Related Grant4"
        , "354" : "State Agency"
        , "357" : "Authorizations"
        , "358" : "House Sponsor 3 (Last Name)"
        , "359" : "House Member 3 Request"
        , "360" : "House Memeber 2 Request"
        , "361" : "House Bill Amount2"
        , "362" : "Senate Client Request"
        , "363" : "Senate Bill Amount"
        , "364" : "Conference Amount"
        , "365" : "NICRA"
        , "366" : "Elected Official 2 - Last Name"
        , "367" : "Elected Official 3 - Last Name"
        , "374" : "Related Grant5"
        , "375" : "Related Grant5 - Related State Department"
        , "376" : "Related Grant5 - Related State Agency"
        , "377" : "Related Agency4"
        , "378" : "Related Agency4 - State Agency"
        , "379" : "Related State Department"
        , "380" : "Related Grant6"
        , "381" : "Related Grant6 - Grant"
        , "382" : "Grant - Parent - Record ID#"
        , "384" : "Status"
        , "385" : "General Post Award Management"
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