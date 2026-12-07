
# Day 18 - Set 3
## Test Strategy

### 1. Automated Testing

Automated testing uses test scripts to verify application functionality.

In this project, pytest is used to:
- Reproduce the discount defect.
- Verify the corrected discount calculation.
- Test discount boundaries.
- Validate exception handling.
- Reset shared state using autouse fixtures.

Advantages:
- Tests can be executed repeatedly.
- Helps identify defects quickly.
- Provides regression protection.
- Reduces manual testing effort.

### 2. Manual Testing

Manual testing involves testing the application manually
without automated test scripts.

Examples:
- Entering coupon details through the application.
- Applying a loyalty reward.
- Checking the displayed final price.
- Verifying error messages.

Advantages:
- Useful for user-interface testing.
- Helps identify usability problems.
- Allows exploratory testing.

### 3. Performance Testing

Performance testing checks how an application behaves
under different workloads.

For this discount application, performance testing
can be performed when:
- Many customers apply discounts simultaneously.
- Thousands of transactions are processed.
- The application handles a large number of coupon requests.

Tools such as Locust or JMeter can be used to
measure response time, throughput and system stability.

### Conclusion

Automated testing provides repeatable regression protection.
Manual testing checks usability and real-world behavior.
Performance testing verifies application speed and stability
under heavy workloads.

All three testing approaches are important for software quality.
