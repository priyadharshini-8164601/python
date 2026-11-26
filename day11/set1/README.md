## Test Cases and Expected Decisions

The following test cases are used to verify the loan eligibility engine under different input conditions.

| Test Case | Applicant | Age | Monthly Income (₹) | Existing EMI (₹) | Credit Score | Employment Type | Existing Loans | Expected Decision |
|---|---|---:|---:|---:|---:|---|---:|---|
| TC01 | Arun | 30 | 60,000 | 10,000 | 780 | Salaried | 1 | Eligible |
| TC02 | Divya | 19 | 50,000 | 5,000 | 750 | Salaried | 0 | Not Eligible – Age below 21 |
| TC03 | Ezhil | 35 | 30,000 | 15,000 | 620 | Salaried | 1 | Not Eligible – Low credit score and income-to-EMI ratio |
| TC04 | Gokul | 40 | 0 | 5,000 | 720 | Salaried | 1 | Invalid – Monthly income cannot be zero |
| TC05 | Indhu | -5 | 40,000 | 5,000 | 700 | Salaried | 0 | Invalid – Negative age |
| TC06 | Bala | 32 | 75,000 | 15,000 | 820 | Salaried | 1 | Eligible |
| TC07 | Farah | 38 | 80,000 | 10,000 | 780 | Self-employed | 3 | Not Eligible – More than 2 existing loans |
| TC08 | Charan | 45 | 90,000 | 20,000 | 750 | Self-employed | 2 | Eligible |
| TC09 | Hari | 28 | 50,000 | 10,000 | 640 | Salaried | 0 | Not Eligible – Credit score below 650 |
| TC10 | Jeeva | 55 | 1,00,000 | 20,000 | 850 | Salaried | 1 | Eligible |

### Additional Validation Test Cases

| Test Case | Input Condition | Expected Result |
|---|---|---|
| VT01 | Negative monthly income | Invalid input |
| VT02 | Negative existing EMI | Invalid input |
| VT03 | Credit score below 300 | Invalid input |
| VT04 | Credit score above 900 | Invalid input |
| VT05 | Negative number of existing loans | Invalid input |
| VT06 | Age above 60 | Not Eligible |
| VT07 | Unsupported employment type | Not Eligible |

### Expected Outcome

- Eligible applicants should receive an appropriate loan decision and interest rate based on their credit score.
- Applicants who fail eligibility conditions should receive a clear rejection reason.
- Invalid inputs should be handled without terminating the program.
- The driver program should demonstrate `for`, `while` (if implemented), `break`, `continue`, and `for-else` control flow.
- The daily approval limit should stop further processing once three applicants are approved.