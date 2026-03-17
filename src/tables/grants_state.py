TABLE_ENV_KEY = "TABLE_ID_GRANTS_CHILDREN_STATE"

PURPOSE = 'Access TFG state grants data in the Quickbase "Grants (Children) State" table.'

DEFAULT_COLUMNS = [
    # Identity & status
    3,   # Record ID#
    10,  # Grant (name)
    87,  # Grant Status
    # Dates
    13,  # Application Due Date
    14,  # Solicitation Released
    15,  # Rolling Due Date
    96,  # Anticipated Due Date
    26,  # Grant - Fiscal Year
    # Geography & agency
    22,  # Related State
    23,  # State Name
    41,  # Related State Department
    65,  # State Agency (text label, not numeric key)
    # Topic & summary
    29,  # Topic
    107, # Parent - Grant Guide / Topic
    18,  # Parent program
    68,  # Simple Summary
    67,  # Simple Eligibility
    66,  # Simple Funding
    # Funding & match
    71,  # Award Range
    93,  # Total Funding
    78,  # Match %
    # Notes
    73,  # TFG Notes
    108, # TFG Notes External
]

# FIELDS: {field_id: (label, type)}
FIELDS = {
    1:   ("Date Created",                            "Date / Time"),
    2:   ("Date Modified",                           "Date / Time"),
    3:   ("Record ID#",                              "Numeric"),
    4:   ("Record Owner",                            "User"),
    5:   ("Last Modified By",                        "User"),
    10:  ("Grant",                                   "Text"),
    12:  ("Related Grant",                           "Numeric"),
    13:  ("Application Due Date",                    "Date"),
    14:  ("Solicitation Released",                   "Date"),
    15:  ("Rolling Due Date",                        "Checkbox"),
    16:  ("Link to background information",          "URL"),
    17:  ("Grant - Link to SharePoint Parent Folder","URL"),
    18:  ("Parent",                                  "Text"),
    19:  ("Parent - Grant - Topic",                  "Multi-select Text"),
    22:  ("Related State",                           "Text"),
    23:  ("State Name",                              "Text"),
    24:  ("Experience records",                      "Report Link"),
    25:  ("Add Experience",                          "Formula - URL"),
    26:  ("Grant - Fiscal Year",                     "Text - Multiple Choice"),
    27:  ("Profile and Summary",                     "File Attachment"),
    29:  ("Topic",                                   "Multi-select Text"),
    41:  ("Related State Department",                "Text"),
    64:  ("Related Agency",                          "Numeric"),
    65:  ("State Agency",                            "Text"),
    66:  ("Simple Funding",                          "Text - Multi-line"),
    67:  ("Simple Eligibility",                      "Text - Multi-line"),
    68:  ("Simple Summary",                          "Text - Multi-line"),
    69:  ("Detailed Summary",                        "Text - Multi-line"),
    70:  ("Eligible Applicants",                     "Text - Multi-line"),
    71:  ("Award Range",                             "Text"),
    72:  ("Contacts",                                "Text - Multi-line"),
    73:  ("TFG Notes",                               "Text - Multi-line"),
    74:  ("Matching and Cost Sharing",               "Text - Multi-line"),
    75:  ("Funding Details",                         "Text - Multi-line"),
    78:  ("Match %",                                 "Text - Multiple Choice"),
    79:  ("Experience records2",                     "Report Link"),
    80:  ("Add Experience2",                         "Formula - URL"),
    81:  ("Application Due Label",                   "Formula - Text"),
    84:  ("Related Grant2",                          "Numeric"),
    87:  ("Grant Status",                            "Text - Multiple Choice"),
    93:  ("Total Funding",                           "Text"),
    95:  ("Parent - Record ID#",                     "Numeric"),
    96:  ("Anticipated Due Date",                    "Text - Multiple Choice"),
    98:  ("Parent - Maximum TFG ID#",                "Numeric"),
    99:  ("Maximum Related Grant5",                  "Numeric"),
    100: ("Anticipated Solicitation Released",       "Text - Multiple Choice"),
    103: ("Related Experience",                      "Numeric"),
    105: ("Calendar Year",                           "Text - Multiple Choice"),
    106: ("Detailed Summary Formula",                "Formula - Text"),
    107: ("Parent - Grant Guide/ Topic",             "Multi-select Text"),
    108: ("TFG Notes External",                      "Text - Multi-line"),
}
