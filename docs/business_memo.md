# Kestrel Home – Service Request Routing
## Business Decision Memo

**To:** Ritu
**Subject:** AI-Assisted Service Request Routing – Pilot Recommendation

### 1. Recommendation

I recommend a controlled pilot of the AI-assisted service routing system, rather than fully automated deployment.

The prototype predicts one of seven service teams from customer request details and provides employee-readable reasons. Employees should review recommendations, especially low-confidence cases.

### 2. Expected Performance

The model achieved **82.22% accuracy** on a chronological validation set of 2,165 historical requests.

- Correct predictions: 1,780
- Incorrect predictions: 385
- Validation error rate: 17.78%

For the hidden test set, I estimate approximately **80–82% accuracy**, using validation performance as the basis. This is an estimate, not a guaranteed result. Actual performance may differ.

### 3. Financial Impact

The supplied business assumptions estimate ₹565 per misrouted request:

- ₹305 internal transfer cost
- ₹260 additional customer contact cost

The 385 validation misroutes represent an estimated cost exposure of **₹2,17,525** across the validation sample.

This is not a claim of actual savings. The model must demonstrate fewer misroutes in a controlled pilot before financial benefits can be confirmed.

The stated bot licence cost is ₹3.2 lakh per year. A pilot should establish whether the improvement justifies this expense.

### 4. Risks and Limitations

- The model still makes incorrect routing decisions.
- Filters & Consumables has the lowest class-wise F1-score (0.76).
- Some requests are confused between Repairs, Billing, Warranty Claims and other teams.
- Low-confidence predictions require manual review.
- Hidden test performance has not yet been measured.

### 5. Plan for Next Week

1. Run the prototype on a controlled sample of incoming requests.
2. Compare AI recommendations with the final team selected by employees.
3. Track routing accuracy, manual overrides, repeat contacts and transfer costs.
4. Review low-confidence cases and improve confusing categories.
5. Decide whether to expand the pilot based on measured results.

### 6. Final Decision

Proceed with a human-supervised pilot. Do not enable autonomous routing yet.

The current 82.22% validation accuracy is promising enough to justify further testing, but not sufficient evidence for unattended production deployment.
