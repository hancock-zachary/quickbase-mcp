#%%
# Create documentation for the main function.
# Documentation for the purpose of the function.
purpose_doc = "Purpose: Access the TFG experience data within the Quickbase \"Grants (Parent)\" table."

# Documentation for the required parameters for the function.
lookup_field_label_doc = """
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
        - 52 -> Label: \"State Agency2\"                                   |   Type: Text
        - 53 -> Label: \"Grant Pricing Level\"                              |   Type: Text - Multiple Choice
        - 54 -> Label: \"Maximum Application Due Date (Prev + Current FY)\" |   Type: Date
        - 55 -> Label: \"Maximum TFG ID#\"                                  |   Type: Numeric
        - 56 -> Label: \"Most Recent Grant Solicitation\"                   |   Type: Multi-select Text
        - 57 -> Label: \"Most Recent (State)\"                              |   Type: Multi-select Text
        - 58 -> Label: \"Maximum Record ID# (State)\"                       |   Type: Numeric
        - 60 -> Label: \"Average Solicitation Month\"                       |   Type: Numeric
        - 61 -> Label: \"Average Solicitation Day\"                         |   Type: Numeric
        - 62 -> Label: \"Anticipated Solicitation Date (Next Year)\"        |   Type: Formula - Date
        - 63 -> Label: \"# of Grant records\"                               |   Type: Numeric
        - 64 -> Label: \"Topic(s)\"                                         |   Type: Multi-select Text
        - 65 -> Label: \"Use Case Topic(s)\"                                |   Type: Multi-select Text
        - 66 -> Label: \"Notes\"                                            |   Type: Text - Multi-line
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
    , "52" : "State Agency2"
    , "53" : "Grant Pricing Level"
    , "54" : "Maximum Application Due Date (Prev + Current FY)"
    , "55" : "Maximum TFG ID#"
    , "56" : "Most Recent Grant Solicitation"
    , "57" : "Most Recent (State)"
    , "58" : "Maximum Record ID# (State)"
    , "60" : "Average Solicitation Month"
    , "61" : "Average Solicitation Day"
    , "62" : "Anticipated Solicitation Date (Next Year)"
    , "63" : "# of Grant records"
    , "64" : "Topic(s)"
    , "65" : "Use Case Topic(s)"
    , "66" : "Notes"
}


#%%
# Column field ids
column_field_values = [
    1, 2, 3, 4, 5, 6, 7, 8, 9
    , 10, 11, 13, 14, 15, 16, 19
    , 20, 21, 22, 23, 26, 29
    , 30, 35, 36, 37, 38, 39
    , 40, 41, 42, 43, 44, 45, 46, 47, 48, 49
    , 50, 51, 52, 53, 54, 55, 56, 57, 58
    , 60, 61, 62, 63, 64, 65, 66
]