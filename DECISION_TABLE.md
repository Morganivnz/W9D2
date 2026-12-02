# Decision Table — Rule-Based Feature v1

## Inputs (valid values)
- age: integer, 0+
- a1c: number, 3.0–20.0
- symptoms: yes / no

## Rules
| Row | age | a1c | symptoms | Action |
|----|----|----|---------|--------|
| 1 | >= 18 | >= 6.5 | any | High risk — diabetes likely. Recommend clinician follow-up. |
| 2 | any | 5.7–6.4 | yes | Moderate risk — prediabetes with symptoms. Recommend testing soon. |
| 3 | any | 5.7–6.4 | no | Moderate risk — prediabetes range. Recommend lifestyle changes and recheck. |
| 4 | any | < 5.7 | yes | Symptoms present but A1C not elevated. Recommend further evaluation. |
| DEFAULT | missing/invalid | any | any | Unable to assess — provide valid age, a1c, and symptoms. |
