## Day 29 — Discrete Mathematics: Practical Applications

### Boolean Algebra
- Combined conditions using `and`, `or`, and `not`.
- Applied De Morgan's laws to simplify logical expressions.
- Used Boolean logic for data validation.

### Algorithm Correctness
- Introduced loop invariants.
- Reviewed initialization, maintenance, and termination.
- Applied invariants to summation and maximum-value algorithms.

### Combinatorics
- Multiplication principle for counting configurations.
- Factorials for arranging tasks.
- Permutations: order matters.
- Combinations: order does not matter.
- Combination formula: \(\binom{n}{r}=\frac{n!}{r!(n-r)!}\).

### Probability
- Basic probability and complementary events.
- Independent events and joint probability.
- Probability of at least one successful event.
- Pipeline reliability calculations.
- Sampling and data quality estimation.

### Python Implementation
File: `probability_exercises.py`

Implemented:
- `calculate_error_rate()` — calculates data error percentages.
- `calculate_pipeline_reliability()` — calculates the probability that all pipeline sources succeed.
- Input validation using `ValueError`.
- Rounding with `round()`.
- Multiple-value validation using `all()`.

### Practical Applications
- Estimating data quality from samples.
- Calculating pipeline reliability across independent sources.
- Validating probability values and record counts.
- Counting possible pipeline configurations and task execution orders.
