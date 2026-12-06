# Temporal Beacon — Experiment 003 Preregistration

**Organization:** Curious Protocol Lab  
**Experiment ID:** TB-EXP-003  
**Protocol version:** 1.0  
**Prepared:** December 6, 2026  
**Status:** Pending approval and independent timestamping

## 1. Objective

Investigate whether information corresponding to a future, independently generated randomness beacon output can be obtained before its conventional availability.

This experiment does not presume that communication backward through time is possible.

## 2. Experimental Parameters

| Parameter | Value |
|---|---|
| Source | NIST Randomness Beacon |
| Target date | December 9, 2026 |
| Target time | 18:00:00 UTC |
| Submission deadline | December 8, 2026, 18:00:00 UTC |
| Target field | `outputValue` |
| Prediction length | 10 binary bits |
| Scoring | Exact match |
| Chance probability per uniform independent prediction | 1/1,024 |
| Delayed publication allowance | 24 hours |
| Source availability cutoff | December 10, 2026, 18:00:00 UTC |
| Substitute target | Prohibited |

## 3. Hypotheses

### Null Hypothesis

Eligible predictions contain no information about the designated future randomness beacon output beyond that expected under conventional chance conditions.

### Alternative Hypothesis

Eligible predictions demonstrate predictive accuracy exceeding that expected under the specified null model.

An observed departure from chance does not independently establish backward information transmission or identify its mechanism.

## 4. Target Extraction

The target shall consist of the first ten binary bits of the designated pulse's `outputValue` field.

The hexadecimal output shall be converted into binary in its original order, preserving leading zeros.

Only the first ten bits shall be used for scoring.

The complete original pulse shall be preserved for independent verification.

## 5. Submission Format

Each submission should contain:

- Experiment identifier: TB-EXP-003.
- A prediction consisting of exactly ten binary digits.
- A participant identifier or account identifier.

Predictions must contain only the digits zero and one.

The authorized submission channels shall be explicitly identified and recorded before submissions open.

## 6. Eligibility

An eligible prediction must:

- Be received through an authorized submission channel.
- Be independently documented as existing before the submission deadline.
- Identify the designated experiment unambiguously.
- Contain a valid ten-bit prediction.
- Satisfy the duplicate submission rules.

A submission's self-reported creation time shall not independently establish eligibility.

The timestamp evidence required for eligibility shall be specified before submissions open.

Submissions with insufficient timing evidence shall be preserved but excluded from formal evaluation.

## 7. Duplicate Submissions

Only the first eligible prediction associated with each participant identifier shall qualify for primary evaluation.

Subsequent predictions, amendments, and duplicates shall be preserved but excluded from primary scoring.

Distinct participant identifiers shall not automatically be assumed to represent independent individuals or systems.

## 8. Submission Freeze

At the submission deadline:

1. Close eligibility for new predictions.
2. Preserve all received submissions.
3. Record the eligible submission set.
4. Generate cryptographic integrity hashes.
5. Obtain independent timestamp evidence.
6. Preserve excluded submissions and their exclusion reasons.

The eligible prediction set shall not be modified based on knowledge of the target output.

## 9. Target Retrieval

Retrieve the NIST Randomness Beacon pulse corresponding to the exact designated timestamp.

Preserve:

- Complete original source response.
- Source URL and retrieval timestamp.
- Pulse identifier.
- Authentication evidence.
- Complete `outputValue`.
- Extracted ten-bit target.
- Relevant technical documentation.

Delayed publication of the exact designated pulse is permitted until the specified availability cutoff.

If the designated pulse remains unavailable or cannot be authenticated by that cutoff, the experiment shall be classified as inconclusive.

No substitute pulse shall be permitted.

## 10. Scoring

Each eligible prediction shall receive one of two scores:

- **Hit:** All ten predicted bits exactly match the target.
- **Miss:** One or more predicted bits differ from the target.

Partial matches shall not count as successes.

Excluded submissions shall not enter the primary hit/miss analysis.

Inconclusive experiments shall be preserved but excluded from hit/miss analysis.

## 11. Statistical Evaluation

Under the assumption of a uniformly distributed ten-bit target, any single fixed prediction has an exact-match probability of:

1/1,024 = 0.09765625%.

The report shall disclose:

- Total submissions received.
- Eligible submissions.
- Excluded submissions and reasons.
- Number of distinct eligible predictions.
- Number of hits and misses.
- Observed hit rate.
- Expected number of hits under the null model.

Because all predictions are evaluated against the same target, their outcomes shall not automatically be treated as independent Bernoulli trials.

The probability of at least one exact match under a uniform target is the number of distinct eligible predictions divided by 1,024.

No claim of statistically significant anomalous communication shall be made solely on the basis of this experiment.

## 12. Stopping Rule

Experiment 003 consists of one designated randomness beacon target.

The experiment shall terminate following authenticated retrieval and evaluation of that target, or upon expiration of the source availability cutoff.

The target, deadline, scoring rules, and evaluation procedures shall not be extended or modified in response to observed results.

## 13. Evidence Preservation

All experimental records shall be preserved according to TB-ARCH/0.1.

Original observations shall remain distinguishable from derived data and subsequent interpretations.

Successful, unsuccessful, excluded, and inconclusive outcomes shall be documented.

## 14. Automation

Approved automated processes may perform:

- Submission monitoring.
- Raw evidence collection.
- Deadline monitoring.
- Integrity hash generation.
- Target retrieval.
- Binary target extraction.
- Preliminary scoring.
- Archival record generation.
- Research report preparation.

Automated processes shall not independently modify experimental conditions, determine ambiguous eligibility, or declare anomalous communication.

## 15. Activation Requirements

Before accepting eligible submissions:

- Confirm that no previously accepted submissions would be affected by these rules.
- Approve and identify authorized submission channels.
- Establish acceptable independent timestamp evidence.
- Verify NIST pulse timestamp conventions and authentication procedures.
- Test target extraction and scoring.
- Independently timestamp the finalized protocol.
- Publish the finalized submission instructions.

If these requirements cannot be satisfied before the submission deadline, the experiment shall not proceed under this schedule.

Any replacement target shall require prospective preregistration.

## 16. Interpretation

A successful prediction may warrant further investigation but does not establish the origin or mechanism of the information.

An unsuccessful prediction does not establish the impossibility of communication across time.

Independent replication and qualified human methodological review are necessary before extraordinary conclusions are warranted.

## 17. Drafting and Review Disclosure

AI-assisted drafting: OpenAI ChatGPT.

Independent human methodological review remains pending.

Final experimental approval and responsibility remain with human project leadership.

---

*Curiosity without presumption. Evidence without distortion. Discovery without prejudice.*

Curious Protocol Lab  
Temporal Beacon Project
