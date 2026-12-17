# Claim preservation

## Ledger
For each material claim record: entity; predicate; quantity and unit; time; attribution/source; modality; condition; comparator; commitment. Preserve the link between fields, not merely each number's presence. Track negation within the claim it limits.

Example (new synthetic material): "In a 12-person pilot, 7 participants reported less rework; time saved was not measured." Ledger: pilot size=12 people; 7 participants report less rework; time measurement absent. "7 tasks took less time" reuses numbers but changes entity, predicate, and measurement. Reject it.

## Protected spans
Copy direct quotations, citations, code, commands, identifiers, labels, and URLs exactly. Keep ordered complete lists when completeness matters. Preserve units and dates; ask before changing inconsistent values. A typographic change inside a quote is still a change.

## Comparison
Read source and candidate side by side. Check each ledger field for addition, omission, reassignment, or stronger certainty. "May help" cannot become "helps". "Associated with" cannot become "caused". "Targeting May, subject to security review" cannot become "launching in May". Restore the original claim or flag a conflict.

Offline literal tests validate known spans and declared fixture contracts. They cannot prove arbitrary semantic equivalence, judge rhetorical quality, or infer truthful new facts. Human/model semantic review remains necessary. A passing quantity scan alone is insufficient.


Preservation gate: span/number checks and phrase alarms find declared violations
but cannot establish meaning. `assess()` always reports semantic review needed;
no-declared-violations is inconclusive, never a preservation pass. `check()` is
only a legacy list of deterministic alarms; an empty list has the same limitation.
Release requires independent semantic comparison of attribution, negation,
quantity-to-noun links, modality, conditions and unsupported additions in both
directions, with source/candidate, reviewer, reasons and uncertainty recorded.
Five adversarial fixtures are held out from the phrase contract bank; they
exercise the required review gate, not automatic semantic detection.
The catalogue contains six advisory rules.
