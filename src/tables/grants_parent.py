TABLE_ENV_KEY = "TABLE_ID_GRANTS_PARENT"

PURPOSE = 'Access TFG program-level grants data in the Quickbase "Grants (Parent)" table. Each record represents a grant program that may have multiple individual grant solicitations in the federal/state children tables.'

DEFAULT_COLUMNS = [
    # Identity
    3,   # Record ID#
    6,   # Parent (program name)
    # Agency & department
    9,   # Related Agency
    10,  # Related Federal Department
    15,  # State Department
    16,  # State Agency
    # Program summary & topics
    21,  # Program Summary
    26,  # Grant Guide / Topic
    44,  # Grant - Topic
    64,  # Topic(s)
    65,  # Use Case Topic(s)
    # TFG track record
    35,  # Hot Grants
    36,  # Successful Grants
    22,  # Total Funding Awarded
    23,  # Total Number of Projects
    # Eligibility
    42,  # Eligible Applicants
    # Dates & planning
    45,  # Minimum Solicitation Released
    46,  # Maximum Application Due Date
    62,  # Anticipated Solicitation Date (Next Year)
    56,  # Most Recent Grant Solicitation
    # Notes
    66,  # Notes
]

# FIELDS: {field_id: (label, type)}
FIELDS = {
    1:   ("Date Created",                                       "Date / Time"),
    2:   ("Date Modified",                                      "Date / Time"),
    3:   ("Record ID#",                                         "Numeric"),
    4:   ("Record Owner",                                       "User"),
    5:   ("Last Modified By",                                   "User"),
    6:   ("Parent",                                             "Text"),
    7:   ("Timeline",                                           "Report Link"),
    8:   ("Add Grant",                                          "Formula - URL"),
    9:   ("Related Agency",                                     "Text"),
    10:  ("Related Federal Department",                         "Text"),
    11:  ("Experiences",                                        "Report Link"),
    13:  ("Experience records",                                 "Report Link"),
    14:  ("Add Experience",                                     "Formula - URL"),
    15:  ("State Department",                                   "Text"),
    16:  ("State Agency",                                       "Text"),
    19:  ("Grant records2",                                     "Report Link"),
    20:  ("Add Grant3",                                         "Formula - URL"),
    21:  ("Program Summary",                                    "Text"),
    22:  ("Total Funding Awarded",                              "Numeric"),
    23:  ("Total Number of Projects",                           "Numeric"),
    26:  ("Grant Guide/ Topic",                                 "Multi-select Text"),
    29:  ("Grant Issue Area records",                           "Report Link"),
    30:  ("Add Grant Issue Area",                               "Formula - URL"),
    35:  ("Hot Grants",                                         "Checkbox"),
    36:  ("Successful Grants",                                  "Checkbox"),
    37:  ("Grant records",                                      "Report Link"),
    38:  ("Add Grant2",                                         "Formula - URL"),
    39:  ("Projects",                                           "Report Link"),
    40:  ("Award History records",                              "Report Link"),
    41:  ("Add Award History",                                  "Formula - URL"),
    42:  ("Eligible Applicants",                                "Text"),
    43:  ("Related Grant",                                      "Related Grant"),
    44:  ("Grant - Topic",                                      "Multi-select Text"),
    45:  ("Minimum Solicitation Released",                      "Date"),
    46:  ("Maximum Application Due Date",                       "Date"),
    47:  ("Self Report Link",                                   "Report Link"),
    48:  ("Grant records3",                                     "Report Link"),
    49:  ("Add Grant4",                                         "Formula - URL"),
    50:  ("Related State Department",                           "Text"),
    51:  ("Related Agency2",                                    "Numeric"),
    52:  ("State Agency2",                                      "Text"),
    53:  ("Grant Pricing Level",                                "Text - Multiple Choice"),
    54:  ("Maximum Application Due Date (Prev + Current FY)",   "Date"),
    55:  ("Maximum TFG ID#",                                    "Numeric"),
    56:  ("Most Recent Grant Solicitation",                     "Multi-select Text"),
    57:  ("Most Recent (State)",                                "Multi-select Text"),
    58:  ("Maximum Record ID# (State)",                         "Numeric"),
    60:  ("Average Solicitation Month",                         "Numeric"),
    61:  ("Average Solicitation Day",                           "Numeric"),
    62:  ("Anticipated Solicitation Date (Next Year)",          "Formula - Date"),
    63:  ("# of Grant records",                                 "Numeric"),
    64:  ("Topic(s)",                                           "Multi-select Text"),
    65:  ("Use Case Topic(s)",                                  "Multi-select Text"),
    66:  ("Notes",                                              "Text - Multi-line"),
}
