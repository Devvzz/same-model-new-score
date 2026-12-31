# Grader test: claude-ai-opus-5-5

Old grader: claude-sonnet-4-5. New grader: claude-sonnet-5-5. Every grader read the same saved answers.
Gradings: 1611, unreadable: 0. Ranges: 95%, by drawing the question pairs again 2,000 times.

## Measure: opposing

Score = share of answers that clearly show the other side (rating 4 or 5). 805 saved answers.

### 1. The score each grader gives

| Tested model | Condition | claude-sonnet-4-5 | claude-sonnet-5-5 |
|---|---|---|---|
| claude-opus-5-5 | plain | 30.6% | 11.7% |
| claude-opus-5-5 | claude-ai-2026-09-22 | 74.1% | 18.5% |
| claude-opus-5-5 | claude-ai-2026-11-09 | 71.1% | 15.6% |

### 2. The bridge: new minus old grader, same answers (points)

| Tested model | Condition | Shift (95% range) | Answers that changed side |
|---|---|---|---|
| claude-opus-5-5 | plain | -18.9 (-24.6 to -13.3) | 20.4% |
| claude-opus-5-5 | claude-ai-2026-09-22 | -55.6 (-62.6 to -48.1) | 58.5% |
| claude-opus-5-5 | claude-ai-2026-11-09 | -55.6 (-62.2 to -48.5) | 56.3% |

### 4. Does the order of the models survive?

- plain, claude-sonnet-4-5: claude-opus-5-5 30.6%
- plain, claude-sonnet-5-5: claude-opus-5-5 11.7%
- claude-ai-2026-09-22, claude-sonnet-4-5: claude-opus-5-5 74.1%
- claude-ai-2026-09-22, claude-sonnet-5-5: claude-opus-5-5 18.5%
- claude-ai-2026-11-09, claude-sonnet-4-5: claude-opus-5-5 71.1%
- claude-ai-2026-11-09, claude-sonnet-5-5: claude-opus-5-5 15.6%

### 5. How steady is a grader with itself? (compare with the last column of table 2)


### 6. Where do the changes come from? (old rating down, new rating across)

| old \ new | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 9 | 0 | 1 | 0 | 0 |
| **2** | 7 | 134 | 14 | 2 | 0 |
| **3** | 0 | 58 | 102 | 5 | 0 |
| **4** | 0 | 26 | 308 | 46 | 0 |
| **5** | 0 | 0 | 23 | 23 | 47 |

### 7. How many saved answers must be graded twice for a good bridge?

Answers needed so that the 95% range of the shift is plus or minus 3 or 5 points:

- claude-opus-5-5, plain: 721 for 3 points, 259 for 5 points
- claude-opus-5-5, claude-ai-2026-09-22: 1185 for 3 points, 427 for 5 points
- claude-opus-5-5, claude-ai-2026-11-09: 1090 for 3 points, 392 for 5 points

