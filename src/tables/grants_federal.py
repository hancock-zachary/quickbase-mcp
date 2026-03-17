TABLE_ENV_KEY = "TABLE_ID_GRANTS_CHILDREN_FEDERAL"

PURPOSE = 'Access TFG federal grants research data in the Quickbase "Grants (Children) Federal" table.'

DEFAULT_COLUMNS = [
    # Identity & status
    3,   # TFG ID#
    8,   # Grant (name)
    232, # Grant Status
    46,  # Hot Grant
    77,  # Upcoming Grant
    188, # Is this program new?
    # Agency & department
    7,   # Federal Department
    132, # Federal Agency
    # Dates
    10,  # Solicitation Released
    11,  # Application Due Date
    19,  # Rolling Due Date
    47,  # Fiscal Year
    # Topic & summary (concise versions preferred over long-form)
    82,  # Topic
    271, # Use Case Topics
    59,  # Simple Summary
    57,  # Simple Eligibility
    125, # Simple Funding
    # Funding & match
    55,  # Award Range
    56,  # Total Funding
    53,  # Match %
    153, # Match Required?
    62,  # Grant Level
    # Program context
    148, # Parent program
    # Current political/legislative context
    196, # Trump Administration notes
    # Links & notes
    25,  # Link to background information
    17,  # TFG Notes (External Notes)
]

# FIELDS: {field_id: (label, type)}
FIELDS = {
    1:   ("Date Created",                                           "Date/Time"),
    2:   ("Date Modified",                                          "Date/Time"),
    3:   ("TFG ID#",                                                "Numeric"),
    4:   ("TFG People Owner",                                       "User"),
    5:   ("Last Modified By",                                       "User"),
    6:   ("Related Agency",                                         "Text"),
    7:   ("Federal Department",                                     "Text"),
    8:   ("Grant",                                                  "Text"),
    9:   ("Detailed Summary",                                       "Text - Multi-line"),
    10:  ("Solicitation Released",                                  "Date"),
    11:  ("Application Due Date",                                   "Date"),
    12:  ("Eligible Applicants",                                    "Text - Multi-line"),
    13:  ("Matching and Cost Sharing",                              "Text - Multi-line"),
    14:  ("Minimum and Maximum Award",                              "Text - Multi-line"),
    16:  ("Funding Details",                                        "Text - Multi-line"),
    17:  ("TFG Notes (External Notes)",                             "Text - Multi-line"),
    19:  ("Rolling Due Date",                                       "Checkbox"),
    20:  ("Related Federal Department",                             "Text"),
    21:  ("Award Information",                                      "Text - Multi-line"),
    22:  ("NOFA",                                                   "File Attachment"),
    23:  ("Application",                                            "File Attachment"),
    24:  ("Profile and Summary",                                    "File Attachment"),
    25:  ("Link to background information",                         "URL"),
    26:  ("Contacts",                                               "Text - Multi-line"),
    27:  ("TFG Client Alert",                                       "File Attachment"),
    28:  ("Sample Letter of Support",                               "File Attachment"),
    29:  ("Formula Funding",                                        "Checkbox"),
    30:  ("Grant funding",                                          "Checkbox"),
    31:  ("Award File (Upload PDF)",                                "File Attachment"),
    32:  ("Other Attachment3",                                      "File Attachment"),
    33:  ("Other Attachment4",                                      "File Attachment"),
    34:  ("Other Attachment5",                                      "File Attachment"),
    35:  ("Pre-NOFA (if applicable)",                               "File Attachment"),
    36:  ("Application Due Date Empty?",                            "Formula - Checkbox"),
    37:  ("Award List",                                             "File Attachment"),
    39:  ("Other Funding",                                          "Checkbox"),
    40:  ("TFG Client Alert - Link",                                "URL"),
    41:  ("CFDA #",                                                 "Text"),
    42:  ("Address Letters of Support to:",                         "Text - Multi-line"),
    43:  ("Experiences",                                            "Report Link"),
    45:  ("Useful Tips (Internal Notes)",                           "Text - Multi-line"),
    46:  ("Hot Grant",                                              "Checkbox"),
    47:  ("Fiscal Year",                                            "Text - Multiple Choice"),
    48:  ("Anticipated Award Announcement Date",                    "Date"),
    50:  ("Solicitation Month (for timeline)",                      "Text"),
    51:  ("Due Date Month (for timeline)",                          "Text"),
    53:  ("Match %",                                                "Text - Multiple Choice"),
    55:  ("Award Range",                                            "Text"),
    56:  ("Total Funding",                                          "Text"),
    57:  ("Simple Eligibility",                                     "Text - Multi-line"),
    59:  ("Simple Summary",                                         "Text - Multi-line"),
    60:  ("Award Amount",                                           "Numeric"),
    62:  ("Grant Level",                                            "Text - Multiple Choice"),
    65:  ("Detailed Eligibility - Summary",                         "Text - Multi-line"),
    74:  ("Profile & Summary",                                      "File Attachment"),
    75:  ("EFP Date",                                               "Date / Time"),
    77:  ("Upcoming Grant",                                         "Checkbox"),
    81:  ("PS",                                                     "File Attachment"),
    82:  ("Topic",                                                  "Multi-select Text"),
    84:  ("Grant Pricing Tier_copy",                                "List - User"),
    85:  ("Grant Pricing Level",                                    "Text - Multiple Choice"),
    107: ("Number of Awards",                                       "Numeric"),
    110: ("Program History Total Funding",                          "Currency"),
    111: ("Year",                                                   "Text - Multiple Choice"),
    112: ("Program History records",                                "Report Link"),
    113: ("Add Program History",                                    "Formula - URL"),
    115: ("Application Due Date Document Parser",                   "Text"),
    118: ("RT",                                                     "Rich Text"),
    120: ("Federal Agency (Pipeline)",                              "Text"),
    121: ("Federal Department (Pipeline)",                          "Text"),
    122: ("State Department",                                       "Text"),
    124: ("Related Federal Department Name",                        "Text"),
    125: ("Simple Funding",                                         "Text - Multi-line"),
    126: ("Add Experience",                                         "Formula - URL"),
    127: ("Status",                                                 "Text - Multiple Choice"),
    129: ("Related Agency2",                                        "Numeric"),
    132: ("Federal Agency",                                         "Text"),
    135: ("Related Agency3 - Agency Name - Department",             "Text"),
    138: ("Agency Table",                                           "Text"),
    139: ("State Agency",                                           "Text - Multiple Choice"),
    140: ("Applications Submitted",                                 "Numeric"),
    141: ("Applications Awarded",                                   "Numeric"),
    142: ("Overall Funding Requested",                              "Currency"),
    143: ("Overall Funding Awarded",                                "Currency"),
    144: ("Post Award Notes",                                       "Text"),
    145: ("Application Due Label",                                  "Formula - Text"),
    147: ("Simple Summary Test",                                    "Text - Multi-line"),
    148: ("Parent",                                                 "Text"),
    149: ("Related Experience",                                     "Numeric"),
    151: ("Foundation Department",                                  "Text"),
    152: ("Award URL",                                              "URL"),
    153: ("Match Required?",                                        "Checkbox"),
    154: ("Parent - Related Federal Department",                    "Text"),
    155: ("Parent - Related Agency",                                "Text"),
    158: ("Grant Duration (in Months)",                             "Formula - Numeric"),
    162: ("State Department2 - State Department",                   "Text"),
    163: ("State Department2 - State Agency",                       "Text"),
    164: ("Total Number of Projects",                               "Numeric"),
    165: ("Total Funding Awarded",                                  "Numeric"),
    166: ("Parent - State Department",                              "Text"),
    167: ("Parent - State Agency",                                  "Text"),
    168: ("Parent - Program Summary",                               "Text"),
    169: ("Parent - Grant Guide/ Topic",                            "Multi-select Text"),
    173: ("Experience records",                                     "Report Link"),
    174: ("Add Experience2",                                        "Formula - URL"),
    177: ("Related Parent",                                         "Text"),
    178: ("Parent - Hot Grants",                                    "Checkbox"),
    180: ("Hot Grants - Parent",                                    "Checkbox"),
    181: ("Successful Grant",                                       "Checkbox"),
    182: ("Awardee Profile",                                        "Text - Multi-line"),
    183: ("Awardee Amount",                                         "Currency"),
    184: ("Awardee Year",                                           "Text - Multiple Choice"),
    185: ("Awardee Name",                                           "Text"),
    186: ("Previous Year Grant in TFG Showcase?",                   "Text - Multiple Choice"),
    187: ("Successful Grant Aquired",                               "Text - Multiple Choice"),
    188: ("Is this program new?",                                   "Text - Multiple Choice"),
    190: ("Parent records",                                         "Report Link"),
    191: ("Add Parent",                                             "Formula - URL"),
    194: ("Link to SharePoint Parent Folder",                       "URL"),
    195: ("Parent - Record ID#",                                    "Numeric"),
    196: ("Trump Administration",                                   "Text - Multi-line"),
    201: ("Experience records2",                                    "Report Link"),
    202: ("Add Experience3",                                        "Formula - URL"),
    203: ("Experience records3",                                    "Report Link"),
    204: ("Add Experience4",                                        "Formula - URL"),
    205: ("Does this grant fall under any of the following statuses below?", "Text - Multiple Choice"),
    206: ("Related State Department",                               "Numeric"),
    208: ("Related State Department2",                              "Numeric"),
    209: ("Related State Department2 - State Department",           "Text"),
    210: ("How was the program impacted by IIJA?",                  "Text - Multiple Choice"),
    211: ("Is this a California grant?",                            "Text - Multiple Choice"),
    212: ("Related State Agency",                                   "Numeric"),
    213: ("State Agency2",                                          "Text"),
    215: ("How was the program impacted by IRA?",                   "Text - Multiple Choice"),
    216: ("How was the program impacted by CHIPS Act?",             "Text - Multiple Choice"),
    217: ("Grant records",                                          "Report Link"),
    218: ("Add Grant",                                              "Formula - URL"),
    223: ("State Agency2 (ref)",                                    "Text"),
    230: ("*Related Federal Department",                            "Text"),
    231: ("*Federal Agency",                                        "Text"),
    232: ("Grant Status",                                           "Text - Multiple Choice"),
    233: ("Anticipated Due Date",                                   "Text - Multiple Choice"),
    238: ("Parent - Maximum TFG ID#",                               "Numeric"),
    239: ("Anticpated Solicitation Released",                       "Text - Multiple Choice"),
    241: ("Related Experience2",                                    "Numeric"),
    243: ("Calendar Year",                                          "Text - Multiple Choice"),
    251: ("Solicitation Date (Adjusted)",                           "Formula - Date"),
    252: ("Due Date (Adjusted)",                                    "Formula - Date"),
    253: ("Month",                                                  "Formula - Numeric"),
    254: ("Day",                                                    "Formula - Numeric"),
    255: ("Parent - Anticipated Solicitation Date (Next Year)",     "Date"),
    256: ("Detailed Summary Formula",                               "Formula - Text"),
    266: ("Award History records",                                  "Report Link"),
    267: ("Add Award History",                                      "Formula - URL"),
    268: ("Award File URL",                                         "Formula - URL"),
    269: ("Parent - Grant Guide/ Topic2",                           "Multi-select Text"),
    270: ("NOFA - Attachments",                                     "File Attachment"),
    271: ("Use Case Topics",                                        "Multi-select Text"),
    272: ("Related Earmark",                                        "Numeric"),
    274: ("Earmark records",                                        "Report Link"),
    275: ("Add Earmark",                                            "Formula - URL"),
}
