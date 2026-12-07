
# Day 18 - Set 1
## Loan Rules Test Design

| Rule | Test Type | Input | Expected Result |
|---|---|---|---|
| Age | Positive | Age = 30 | Pass |
| Age | Negative | Age = 18 | Fail |
| Age | Boundary | Age = 21 | Pass |
| Age | Boundary | Age = 60 | Pass |
| Age | Edge | Age = -1 | ValueError |
| Income/EMI | Positive | Income = 60000, EMI = 20000 | Pass |
| Income/EMI | Negative | Income = 50000, EMI = 20000 | Fail |
| Income/EMI | Boundary | Income = 60000, EMI = 20000 | Pass |
| Income/EMI | Edge | EMI = 0 | Pass |
| Credit Score | Positive | Score = 800 | Excellent |
| Credit Score | Negative | Score = 600 | Poor |
| Credit Score | Boundary | Score = 650 | Fair |
| Credit Score | Boundary | Score = 750 | Excellent |
| Credit Score | Edge | Score = 950 | ValueError |
| Employment | Positive | Salaried | Pass |
| Employment | Positive | Self-employed | Pass |
| Employment | Negative | Unemployed | Fail |
| Existing Loans | Positive | 1 loan | Pass |
| Existing Loans | Negative | 3 loans | Fail |
| Existing Loans | Boundary | 2 loans | Pass |
| Existing Loans | Edge | -1 loan | ValueError |
| Overall | Positive | All rules satisfied | Eligible |
| Overall | Negative | One rule fails | Not eligible |

