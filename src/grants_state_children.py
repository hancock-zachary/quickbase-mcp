#%%
# Create documentation for the main function.
# Documentation for the purpose of the function.
purpose_doc = "Purpose: Access the TFG state grants data within the Quickbase \"Grants (Children) State\" table."

# Documentation for the required parameters for the function.
lookup_field_label_doc = """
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
        - 98 -> Label: \"Parent - Maximum TFG ID#\"                 |   Type: Numeric
        - 99 -> Label: \"Maximum Related Grant5\"                   |   Type: Numeric
        - 100 -> Label: \"Anticipated Solicitation Released\"       |   Type: Text - Multiple Choice
        - 103 -> Label: \"Related Experience\"                      |   Type: Numeric
        - 105 -> Label: \"Calendar Year\"                           |   Type: Text - Multiple Choice
        - 106 -> Label: \"Detailed Summary Formula\"                |   Type: Formula - Text
        - 107 -> Label: \"Parent - Grant Guide/ Topic\"            |   Type: Multi-select Text
        - 108 -> Label: \"TFG Notes External\"                     |   Type: Text - Multi-line
"""
lookup_method_doc = """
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
"""
lookup_value_doc = """
lookup_value:
    - The lookup_value is determined by both the lookup_field_label and the lookup_method.
    - Format as text (for versatility).
"""
required_parameters_doc = f"""
Required Parameters:
    {lookup_field_label_doc}
    {lookup_method_doc}
    {lookup_value_doc}
"""

# Documentation for the optional parameters for the function.
columns_doc = """
columns:
    - Takes an input of a list of integers.
    - Ex: [1, 2, 3]
        - This input would cause the program to only query for \"Date Created\", \"Date Modified\", and an ID number.
    - '*' can be passed in. This value will cause all columns to be called.
"""
top_doc = """
top:
    - Takes an input integer.
    - Number of results will be capped at input number.
"""
skip_doc = """
skip:
    - Takes an input integer.
    - Will skip the top x records retrieved from the API call.
"""
optional_parameters_doc = f"""
Optional Parameters:
    {columns_doc}
    {top_doc}
    {skip_doc}
"""

# Documentation for the additional information for the function.
additional_info_doc = f"""
Additional information:
    Sample queries:
        - Queries are made from all three parameters -> {{lookup_field_label}}.{{lookup_method}}.{{lookup_value}}
        - To query a particular field and exclude a string:
            - Ex: {{'7'.XCT.'Fred'}}
        - To query any field for a date:
            - Ex: {{'0'.OAF.'3/31/01'}}
        - To query for records owned by the current user:
            - {{'4'.TV.'_curuser_'}}
        - To query for records modified by the current user:
            - {{'5'.TV.'_curuser_'}}
    Querying on Dates and Times:
        - You can query on dates (yyyy-MM-dd) or on times in milliseconds, but you cannot query on date-time values in the standard "yyyy-MM-dd hh:mm:ss" format.
    Special Matching Values in a Query String:
        - Certain field types use special values with a given comparison operator. For example, you may want to query on a Checkbox field. You may want all records where a Checkbox is either checked or not. In cases like this, you can use special matching values in your query string to return records with the value you want.
        - Checkbox: 1 or 0
    """

# Complete documentation.
function_documentation = f"""
{purpose_doc}
{required_parameters_doc}
{optional_parameters_doc}
{additional_info_doc}
"""


#%%
# Field mappings of all ids to their column names.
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
    , "98" : "Parent - Maximum TFG ID#"
    , "99" : "Maximum Related Grant5"
    , "100" : "Anticipated Solicitation Released"
    , "103" : "Related Experience"
    , "105" : "Calendar Year"
    , "106" : "Detailed Summary Formula"
    , "107" : "Parent - Grant Guide/ Topic"
    , "108" : "TFG Notes External"
}


#%%
# Column field ids
column_field_values = [
    1, 2, 3, 4, 5
    , 10, 12, 13, 14, 15, 16, 17, 18, 19
    , 22, 23, 24, 25, 26, 27, 29
    , 41
    , 64, 65, 66, 67, 68, 69
    , 70, 71, 72, 73, 74, 75, 78, 79
    , 80, 81, 84, 87, 93, 95, 96, 98, 99
    , 100, 103, 105, 106, 107, 108
]