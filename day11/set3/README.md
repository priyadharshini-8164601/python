## Edge Case Handling

Edge cases are tested to ensure that the insurance premium calculator handles unusual, invalid, and boundary inputs correctly without terminating the program unexpectedly.

### Edge Cases and Expected Results

| Test Case | Input Condition | Expected Result |
|---|---|---|
| EC01 | Applicant age below 18 | Not Eligible – Age below minimum eligibility limit |
| EC02 | Applicant age above 60 | Not Eligible – Age exceeds maximum eligibility limit |
| EC03 | Height is zero | Invalid – Height must be greater than zero |
| EC04 | Weight is zero | Invalid – Weight must be greater than zero |
| EC05 | Negative height or weight | Invalid – Negative values are not accepted |
| EC06 | BMI is below 18.5 | Underweight category with 5% premium loading |
| EC07 | BMI is exactly 18.5 | Normal category with 0% loading |
| EC08 | BMI is exactly 25 | Overweight category with 10% loading |
| EC09 | BMI is exactly 30 | Obese category with 20% loading |
| EC10 | BMI is 40 or above | Not Eligible – BMI exceeds the permitted limit |
| EC11 | Policy term is neither 10 nor 20 years | Invalid – Unsupported policy term |
| EC12 | Smoker input is neither Yes nor No | Invalid – Unsupported smoker status |
| EC13 | Age, height, weight, or policy term contains non-numeric text | Invalid – Value conversion error |
| EC14 | Age is entered as an empty string | Invalid – Empty input cannot be converted |

### Explanation of Important Edge Cases

1. **Age Boundary:** The applicant must be between 18 and 60 years old. Applicants outside this range are not eligible.

2. **Invalid Height and Weight:** Height and weight must be positive numbers. Zero or negative values are rejected to prevent incorrect BMI calculations.

3. **BMI Boundary:** The calculator checks BMI ranges carefully. For example, BMI 18.5 belongs to the Normal category, 25 belongs to Overweight, and 30 belongs to Obese.

4. **Maximum BMI Limit:** Applicants with BMI greater than or equal to 40 are considered not eligible according to the assignment rules.

5. **Invalid Policy Term:** Only 10-year and 20-year policy terms are supported. Any other value is rejected.

6. **Invalid Smoker Status:** The input must be either Yes or No. Other values are treated as invalid.

7. **Type Conversion Errors:** If the user enters text or leaves a numeric field empty, the program handles the `ValueError` using exception handling instead of crashing.

### Expected Outcome

- Invalid inputs should be identified and handled properly.
- BMI should be calculated only when height and weight are valid.
- Premium loading should be applied according to the applicant's BMI category and smoking status.
- Applicants who fail eligibility conditions should receive a clear rejection reason.
- The program should continue processing other applicants even when one applicant has invalid data.

**Note:** The premium amounts and eligibility conditions used in this assignment are illustrative business rules for learning purposes, not actual insurance underwriting criteria.