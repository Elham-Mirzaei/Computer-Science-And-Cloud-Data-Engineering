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