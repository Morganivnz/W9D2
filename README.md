## Rule Behavior

Inputs:
- age (int)
- a1c (float)
- symptoms (yes/no)

Example:
python -m src.app --age 30 --a1c 6.5 --symptoms yes

Output:
label=high
High risk: diabetes likely. Recommend clinician follow-up.

Decision Table: DECISION_TABLE.md

