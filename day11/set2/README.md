## Boundary Testing

The following boundary test values are used to verify the progressive electricity billing slab calculations.

### Test Inputs and Expected Energy Charges

| Test Case | Units Consumed | Slab Calculation | Expected Energy Charge (₹) |
|---|---:|---|---:|
| BT01 | 100 | 100 × 1.50 | 150.00 |
| BT02 | 101 | (100 × 1.50) + (1 × 2.50) | 152.50 |
| BT03 | 200 | (100 × 1.50) + (100 × 2.50) | 400.00 |
| BT04 | 201 | (100 × 1.50) + (100 × 2.50) + (1 × 4.00) | 404.00 |
| BT05 | 400 | (100 × 1.50) + (100 × 2.50) + (200 × 4.00) | 1,200.00 |
| BT06 | 401 | (100 × 1.50) + (100 × 2.50) + (200 × 4.00) + (1 × 6.00) | 1,206.00 |

### Expected Outcome

- 100 units should be charged entirely at ₹1.50 per unit.
- 101 units should apply the second slab rate only to the additional unit.
- 200 units should correctly reach the end of the second slab.
- 201 units should apply the third slab rate to the additional unit.
- 400 units should correctly reach the end of the third slab.
- 401 units should apply the fourth slab rate to the additional unit.

**Note:** These test cases verify only the energy charge. Fixed charges, late payment surcharge, and online payment rebate are calculated separately when determining the final bill.