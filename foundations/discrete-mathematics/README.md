# Discrete Mathematics

## Day 25 — Logic, Sets, Relations, and Functions

### 1. Propositional Logic

A proposition is a statement that is either true or false.

| Operator | Symbol | Meaning |
|---|---|---|
| AND | `∧` | True if both are true |
| OR | `∨` | True if at least one is true |
| NOT | `¬` | Reverses the truth value |
| XOR | `⊕` | True if exactly one is true |
| Implication | `⇒` | If P, then Q |

**Implication:** `P ⇒ Q` is false only when P is true and Q is false.

Related forms:
- Converse: `Q ⇒ P`
- Inverse: `¬P ⇒ ¬Q`
- Contrapositive: `¬Q ⇒ ¬P`

The original implication and its contrapositive are logically equivalent.

### 2. Sets

A set is an unordered collection of unique elements.

Example: `A = {1, 2, 3, 4}`

| Operation | Symbol | Meaning |
|---|---|---|
| Union | `A ∪ B` | All unique elements |
| Intersection | `A ∩ B` | Elements in both sets |
| Difference | `A − B` | Elements in A but not B |
| Symmetric difference | `A △ B` | Elements in either set, but not both |

**Cardinality:** `|A|` represents the number of elements in A.

`|A ∪ B| = |A| + |B| − |A ∩ B|`

**Cartesian product:** `A × B` creates all possible ordered pairs.

`|A × B| = |A| × |B|`

### 3. Relations

A relation is a subset of a Cartesian product.

Important properties:

- Reflexive: Every element is related to itself.
- Symmetric: If `(a,b)` exists, `(b,a)` must exist.
- Antisymmetric: If both `(a,b)` and `(b,a)` exist, then `a = b`.
- Transitive: If `(a,b)` and `(b,c)` exist, `(a,c)` must exist.

A partial order is reflexive, antisymmetric, and transitive.

An equivalence relation is reflexive, symmetric, and transitive.

### 4. Functions

A function maps every input in its domain to exactly one output.

Important terms:
- Domain: Set of allowed inputs.
- Codomain: Set of possible outputs.
- Range: Set of outputs actually produced.

Function properties:

- Injective: Different inputs produce different outputs.
- Surjective: Every element in the codomain is reached.
- Bijective: Both injective and surjective.

### 5. Computer Science Applications

- Logic: Conditional statements and validation rules.
- Sets: Deduplication, membership checks, and data integration.
- Cartesian products: Foundation of relational database operations such as CROSS JOIN.
- Relations: Modeling connections between entities and ordering.
- Functions: Modeling transformations from inputs to outputs.

---

**Day 25 Status:** Completed

## Day 26 — Mathematical Reasoning and Deeper Practice

### Mathematical Proofs
- **Direct proof:** Derive a conclusion from assumptions using definitions and logical steps.
- **Counterexample:** Disprove a universal statement with one example.
- **Proof by contradiction:** Assume the opposite and derive a contradiction.
- Even integer: \(n=2k\).
- Odd integer: \(n=2k+1\).

### Set Identities and Laws
- Commutative, associative, and distributive laws.
- Set difference: \(A-B\).
- Symmetric difference: \(A\triangle B=(A-B)\cup(B-A)\).
- De Morgan's laws:
  - \((A\cup B)^c=A^c\cap B^c\)
  - \((A\cap B)^c=A^c\cup B^c\)

### Relations
- Reviewed reflexive, symmetric, antisymmetric, and transitive properties.
- **Equivalence relation:** Reflexive, symmetric, and transitive.
- **Partial order:** Reflexive, antisymmetric, and transitive.

### Functions
- Function composition: \((f\circ g)(x)=f(g(x))\).
- Composition order matters.
- Inverse functions reverse the original function's operations.
- A function and its inverse undo each other.

### Practical Applications
- Python set intersection using `&` to identify overlapping records.
- Function composition for sequential data transformations.
- Example: normalizing electricity prices and rounding results.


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