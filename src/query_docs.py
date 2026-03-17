"""
Shared query documentation for all Quickbase MCP tools.

This module is the single source of truth for operator docs, query syntax,
compound query examples, and cross-table workflow guidance. It is written
once here and assembled into each tool's description at startup.
"""


# ==============================================================================
# WHERE PARAMETER
# ==============================================================================
_WHERE_DOC = """
where:
    A Quickbase query string that filters which records to return.

    Single condition:     {field_id.OPERATOR.value}
    Compound AND:         {cond1}AND{cond2}AND{cond3}
    Compound OR:          {cond1}OR{cond2}
    Mixed AND/OR:         {cond1}AND{cond2}OR{cond3}   (evaluated left to right, no grouping)

    Value format by type:
        Text field:           {8.CT.infrastructure}
        Exact text:           {232.EX.Open}
        Date (yyyy-MM-dd):    {11.OAF.2025-03-01}
        Relative date range:  {11.IR.'this-month'}
        Checkbox:             {160.EX.1}   (1 = checked, 0 = unchecked)
        Multi-select Text:    {82.HAS.Transportation}   or   {82.EX.'Transportation;Water'}
        Current user:         {4.TV._curuser_}
"""


# ==============================================================================
# QUERY OPERATORS
# ==============================================================================
_OPERATORS_DOC = """
operators — the middle value in {field_id.OPERATOR.value}:

    Text / general comparison:
        CT    Contains text
        XCT   Does not contain text
        EX    Is exactly equal to. For Multi-select Text: wrap in single quotes, separate with semicolons — EX.'Value1;Value2'
        XEX   Is not equal to
        SW    Starts with
        XSW   Does not start with
        HAS   Contains specific value(s) — use for Multi-select Text and List-User fields
        XHAS  Does not contain specific value(s) — use for Multi-select Text and List-User fields

    User fields:
        TV    True Value — matches by user ID, email, or screen name. Use _curuser_ for the current user.
        XTV   Not True Value

    Numeric comparison:
        LT    Less than
        LTE   Less than or equal to
        GT    Greater than
        GTE   Greater than or equal to

    Date comparison:
        BF    Is before a date
        OBF   Is on or before a date
        AF    Is after a date
        OAF   Is on or after a date
        IR    Is in a relative date range. Supported range values:
                  today, yesterday, this-week, last-week, next-7-days, last-7-days,
                  this-month, last-month, next-30-days, last-30-days,
                  this-quarter, last-quarter, this-year, last-year
        XIR   Is NOT in the specified relative date range
"""


# ==============================================================================
# OPTIONAL PARAMETERS
# ==============================================================================
_OPTIONAL_PARAMS_DOC = """
columns (optional):
    List of field IDs to return, e.g. [3, 8, 11, 232].
    Defaults to the most commonly useful fields for this table.
    Pass '*' to return every field (produces more data, use only when needed).

top (optional):
    Maximum number of records to return. Default: 50.
    Increase for larger result sets (e.g. top=200 for a broad search).

skip (optional):
    Number of records to skip — used for pagination.
    Example: first page top=50 skip=0, second page top=50 skip=50.
"""


# ==============================================================================
# COMPOUND QUERY EXAMPLES
# ==============================================================================
_COMPOUND_EXAMPLES_DOC = """
Compound query examples (federal grants table):

    Open grants with a deadline this month:
        {232.EX.Open}AND{11.IR.'this-month'}

    Open transportation grants eligible for local governments:
        {232.EX.Open}AND{82.HAS.Transportation}AND{57.CT.local government}

    Hot grants that are open and have no match requirement:
        {46.EX.1}AND{232.EX.Open}AND{153.EX.0}

    Grants TFG has won before in a specific federal agency:
        {132.CT.DOT}AND{181.EX.1}

    Grants impacted by IIJA that are currently open:
        {210.XEX.No Impact}AND{232.EX.Open}

    New programs with upcoming deadlines in the next 30 days:
        {188.EX.Yes}AND{11.IR.'next-30-days'}AND{232.EX.Open}

Compound query examples (experiences table):

    Successful grant experiences for a specific federal department:
        {139.CT.Transportation}AND{160.EX.1}AND{146.EX.1}

    Recent grant writing experiences for a client organization:
        {100.CT.client name}AND{230.EX.1}AND{162.EX.FY2024}

    All successful experiences where TFG secured funding:
        {160.EX.1}AND{79.EX.1}

Compound query examples (state grants table):

    Open state grants for a specific state in a topic area:
        {23.EX.California}AND{87.EX.Open}AND{29.HAS.Transportation}

    State grants with upcoming deadlines and no match requirement:
        {87.EX.Open}AND{13.IR.'next-30-days'}AND{15.EX.0}
"""


# ==============================================================================
# CROSS-TABLE WORKFLOW GUIDANCE
# ==============================================================================
_WORKFLOW_DOC = """
Cross-table workflows — chain tools together for deeper research:

  TABLE RELATIONSHIPS:
      grants_federal.Parent (field 148)          links to  grants_parent.Parent (field 6)
      grants_federal.TFG ID# (field 3)           links to  grants_state via grants_state.Related Grant (field 12)
      grants_parent.Record ID# (field 3)         is the parent of multiple federal and state grants

      grants_parent → experiences                via experiences.field 289 (Grant - Parent) CT 'program name'
                                                 or experiences.field 302 (Related Parent) CT 'program name'
      grants_federal → experiences               via experiences.field 406 (Grant) CT 'grant name'
                                                 or experiences.field 291 (Related Grant) numeric match
      grants_state → experiences                 via experiences.field 374 (Related Grant5) or field 380 (Related Grant6)

  NOTE: Award History and Earmark (Grant Application) tables exist in Quickbase but are
  not actively populated. Do not suggest querying them for historical funding data or
  earmark tracking — use the experiences table instead.

  WORKFLOW 1 — Grant landscape for a topic or client:
      Step 1: grants_parent   | field 26 (Grant Guide/Topic) HAS 'topic'
                                → find all programs in this area; note Total Funding Awarded (field 22)
      Step 2: grants_federal  | field 82 (Topic) HAS 'topic' AND field 232 (Grant Status) EX 'Open'
                                → find currently open federal grants
      Step 3: grants_state    | field 29 (Topic) HAS 'topic' AND field 87 (Grant Status) EX 'Open'
                                → find currently open state grants
      Step 4: experiences     | field 289 (Grant - Parent) CT 'program name' AND field 160 (Success) EX 1
                                → all TFG wins on this program regardless of grant year
      Step 5: experiences     | field 139 (Related Federal Department) CT 'agency' AND field 160 (Success) EX 1
                                → broader TFG track record with this agency

  WORKFLOW 2 — Deadline monitoring (weekly grant calendar):
      Step 1: grants_federal  | field 11 (Application Due Date) IR 'this-month' AND field 232 (Grant Status) EX 'Open'
                                → grants due this month
      Step 2: grants_federal  | field 46 (Hot Grant) EX 1 AND field 11 (Application Due Date) IR 'next-30-days'
                                → TFG-flagged priority grants due soon
      Step 3: grants_state    | field 13 (Application Due Date) IR 'this-month' AND field 87 (Grant Status) EX 'Open'
                                → state grants due this month

  WORKFLOW 3 — Agency track record (before a pitch or proposal):
      Step 1: grants_federal  | field 132 (Federal Agency) CT 'agency name' AND field 181 (Successful Grant) EX 1
                                → grants TFG has won from this agency
      Step 2: experiences     | field 139 (Related Federal Department) CT 'department' AND field 160 (Success) EX 1
                                → past successful project work with this agency
      Step 3: grants_parent   | field 9 (Related Agency) CT 'agency name'
                                → program-level summary and total funding awarded

  WORKFLOW 4 — Client eligibility screening:
      Step 1: grants_federal  | field 57 (Simple Eligibility) CT 'client type' AND field 232 (Grant Status) EX 'Open'
                                → open grants the client type is eligible for
      Step 2: grants_federal  | field 12 (Eligible Applicants) CT 'client type' AND field 232 (Grant Status) EX 'Open'
                                → cross-check with detailed eligibility field
      Step 3: grants_state    | field 67 (Simple Eligibility) CT 'client type' AND field 87 (Grant Status) EX 'Open'
                                → state grants they qualify for

  WORKFLOW 5 — Capability statement / past performance:
      Step 1: experiences     | field 289 (Grant - Parent) CT 'program name' AND field 160 (Success) EX 1
                                → all successful TFG work on a specific grant program across all years
      Step 2: experiences     | field 100 (Related Organization) CT 'client name'
                                → all TFG work for a specific client organization
      Step 3: experiences     | field 146 (svcGrants) EX 1 AND field 160 (Success) EX 1 AND field 162 (Fiscal Year) EX 'FY2024'
                                → successful grant writing work in a given fiscal year
"""


def build_tool_description(table_module) -> str:
    """Assemble a complete MCP tool description from a table config module."""
    field_lines = "\n".join(
        f"        {fid:>4} -> Label: \"{label}\" | Type: {ftype}"
        for fid, (label, ftype) in table_module.FIELDS.items()
    )
    return (
        f"{table_module.PURPOSE}\n"
        f"\nREQUIRED PARAMETER:{_WHERE_DOC}"
        f"\nAVAILABLE FIELDS (use field IDs in your where clause):\n"
        f"{field_lines}\n"
        f"\nOPERATORS:{_OPERATORS_DOC}"
        f"\nOPTIONAL PARAMETERS:{_OPTIONAL_PARAMS_DOC}"
        f"\nCOMPOUND QUERY EXAMPLES:{_COMPOUND_EXAMPLES_DOC}"
        f"\nCROSS-TABLE WORKFLOWS:{_WORKFLOW_DOC}"
    )
