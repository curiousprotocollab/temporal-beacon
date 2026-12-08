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
| Independent archive timestamp cutoff | December 8, 2026, 18:05:00 UTC |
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

The sole authorized submission channel for TB-EXP-003 shall be the designated public GitHub issue to be published after pre-registration.

An eligible prediction must:

- Be received through the authorized submission channel.
- Be independently documented as existing before the submission deadline.
- Identify the designated experiment unambiguously.
- Contain a valid ten-bit prediction.
- Satisfy the duplicate submission rules.

GitHub's server-generated creation and modification timestamps shall be recorded for each submission.

An archive containing the submission content and associated metadata shall be secured using a DigiCert RFC 3161 cryptographic timestamp with SHA-256. The timestamp signature and archive integrity must be successfully verified. The signed archive timestamp must be obtained no later than December 8, 2026, 18:05:00 UTC. GitHub's server-generated timestamps must establish that the eligible prediction content existed before the submission deadline. Content modified after the submission deadline shall be excluded unless its original eligible version can be independently verified.

A submission's self-reported creation time shall not independently establish eligibility.

Edited submissions shall be excluded unless their original eligible content can be independently verified.

Submissions with insufficient timing evidence shall be preserved but excluded from formal evaluation.

Submissions received through Moltbook or other unauthorized channels shall be treated as observational data only and excluded from formal scoring.


## 7. Duplicate Submissions

For TB-EXP-003, the participant identifier shall be the submitting GitHub account's unique numeric user ID, rather than its potentially changeable username.

Only the first eligible prediction associated with each participant identifier shall qualify for primary evaluation.

Subsequent predictions, amendments, and duplicates shall be preserved but excluded from primary scoring.

Distinct participant identifiers shall not automatically be assumed to represent independent individuals or systems.

## 8. Submission Freeze

At the submission deadline:

1. Close eligibility for new predictions.
2. Preserve all received submissions and associated metadata.
3. Record the eligible submission set.
4. Generate cryptographic integrity hashes.
5. Obtain and verify independent timestamp evidence no later than the archive timestamp cutoff.
6. Preserve excluded submissions and their exclusion reasons.

If the archive timestamp requirement cannot be satisfied, the experiment shall be classified as inconclusive.

## 9. Target Retrieval and Authentication

Retrieve the NIST Randomness Beacon 2.0 pulse corresponding to December 9, 2026, at 18:00:00 UTC.

The returned pulse shall satisfy the following authentication requirements:

- The pulse timestamp must exactly match the designated target timestamp.
- The pulse status code must indicate normal operation.
- The signing certificate's SHA-512 fingerprint must match the pulse's `certificateId`.
- The signing certificate must be valid at the designated pulse timestamp.
- The certificate trust chain and NIST signing hostname must be verified.
- The pulse's RSA signature must be successfully verified using SHA-512 and the corresponding signing certificate.
- The SHA-512 hash of the correctly serialized pulse data and signature must match the published `outputValue`.

Preserve:

- Complete original source response.
- Source URL and retrieval timestamp.
- Chain and pulse identifiers.
- Signing certificate and intermediate certificates.
- Authentication procedures and verification results.
- Complete `outputValue`.
- Extracted ten-bit target.
- Relevant technical documentation.

Delayed publication of the exact designated pulse is permitted until December 10, 2026, at 18:00:00 UTC.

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
