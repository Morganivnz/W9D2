# W9D2
AI API Integration 

## Rule Behavior (v1)

**Inputs**
- `--age` (int, 0+)
- `--a1c` (float, 3.0–20.0)
- `--symptoms` (yes/no)

**Example command**
```bash
python -m src.app --age 30 --a1c 6.5 --symptoms yes


---

# E) Decision Table doc (how to do it fast)

### Option 1 (fastest): put it in your repo as a markdown doc
Create file: `DECISION_TABLE.md` and paste:

```md
# Rule-Based Feature v1 — Decision Table

**Inputs**
- age (0+)
- a1c (3.0–20.0)
- symptoms (yes/no)

| Row | age | a1c | symptoms | Action |
|---|---|---|---|---|
| 1 | >=18 | >=6.5 | any | High risk: diabetes likely. Recommend clinician follow-up. |
| 2 | any | 5.7–6.4 | yes | Moderate risk: prediabetes + symptoms. Recommend testing soon. |
| 3 | any | 5.7–6.4 | no | Moderate risk: prediabetes range. Recommend lifestyle + recheck. |
| 4 | any | <5.7 | yes | Symptoms present but A1C not elevated. Recommend check glucose/other causes. |
| DEFAULT | missing/invalid | any | any | Unable to assess: provide valid age, a1c, symptoms. |
