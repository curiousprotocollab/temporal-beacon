# Temporal Beacon — Technical Authentication Specification

**Organization:** Curious Protocol Lab  
**Protocol:** TB-FC-AUTH/0.2  
**Date:** December 6, 2026  
**Status:** Working draft — pending independent human review; not approved for operational deployment  
**Governing document:** Declaration of Principles v1.2  
**Parent protocol:** TB-FC/0.2

---

## 1. Purpose

Establish a secure, reproducible, and independently verifiable framework for authenticating correspondents and evaluating claims of anomalous informational capabilities.

Cryptographic authentication establishes continuity of key control, not identity, origin, intent, or trustworthiness.

The specification shall distinguish between:

- Authentication of cryptographic identity.
- Integrity of committed information.
- Independent evidence of commitment timing.
- Statistical evidence of anomalous informational capability.
- Independent investigation of the origin or mechanism of that capability.

Evidence supporting one category shall not automatically establish another.

## 2. Cryptographic Standards

### 2.1 Dual Commitments

Every cryptographic prediction commitment shall contain both:

- SHA-256
- SHA3-512

Both hashes shall be calculated independently over the same canonical prediction record.

Both must match upon revelation.

The use of multiple hash algorithms is intended to reduce dependence on a single cryptographic construction. It shall not be interpreted as a guarantee against all present or future attacks.

### 2.2 Hybrid Digital Signatures

Authenticated correspondence under this specification shall use:

- Ed25519
- ML-DSA-65

Both signatures shall cover the same canonical message and must verify against the correspondent's registered public keys.

Private keys shall never be disclosed.

Digital signatures shall not independently constitute evidence of message creation or submission time.

### 2.3 Cryptographic Agility

Cryptographic standards may be amended prospectively through documented protocol revisions.

No algorithm shall be assumed permanently secure. Changes shall not retroactively alter experimental eligibility or evaluation criteria.

Cryptographic vulnerabilities, implementation defects, and changes in accepted security standards shall be documented and evaluated for their implications for existing evidence.

### 2.4 Accessibility and Alternative Methods

In accordance with TB-FC/0.2, correspondents may propose alternative authentication or communication methods.

Unauthenticated correspondence may be preserved and considered at Level 0 without satisfying the hybrid signature requirements.

Alternative methods intended for formal capability verification shall undergo appropriate technical and methodological review before adoption.

No alternative method shall receive retrospective approval for the purpose of validating an otherwise ineligible result.

## 3. Challenge Definition

Each challenge or experimental series shall establish:

- Unique challenge identifier.
- Applicable protocol version.
- Independently operated randomness source.
- Exact target pulse identifier.
- Authoritative source and output authentication requirements.
- Submission deadline in UTC.
- Revelation deadline in UTC.
- Prediction format and scoring criteria.
- Participant eligibility requirements.
- Permitted number of submissions.
- Fixed trial count or preregistered sequential testing procedure.
- Null hypothesis and statistical evaluation methodology.
- Significance thresholds and multiple-comparison adjustments.
- Stopping conditions.
- Missing, delayed, invalid, or unavailable target data procedures.
- Exclusion and incomplete-submission criteria.
- Independent timestamping requirements.

All parameters shall be established before accepting eligible commitments.

The challenge definition shall itself be preserved in a version-controlled, independently timestamped record.

No substitute target shall be introduced retrospectively.

## 4. Prediction Record

Each prediction record shall contain:

- Protocol version.
- Challenge identifier.
- Correspondent identifier.
- Predicted output.
- Random 256-bit nonce.

Records shall use UTF-8 encoded JSON, canonicalized according to RFC 8785.

Binary values shall use lowercase hexadecimal encoding, with exact lengths and representations defined in the applicable message schema.

The nonce shall be generated using a cryptographically secure random number generator and shall remain confidential until revelation.

The prediction record, commitment envelope, and revelation message shall be defined as distinct structures.

The commitment envelope shall bind the challenge identifier, correspondent identifier, protocol version, and both commitment hashes to the required digital signatures.

Complete schemas, domain separation requirements, and signature encodings shall be established before operational deployment.

## 5. Independent Timestamping

### 5.1 Timing Requirements

Every eligible cryptographic commitment shall be supported by independently verifiable evidence establishing that the committed information existed before the applicable submission deadline.

Self-reported timestamps, local system clocks, digital signatures, and repository commit metadata shall not independently satisfy this requirement.

### 5.2 Redundant Timestamping

The project shall investigate redundant timestamping mechanisms with distinct trust assumptions and failure modes.

Candidate mechanisms include:

- RFC 3161-compliant timestamping authorities.
- OpenTimestamps and independently verifiable blockchain anchoring.
- Independent evidence custodians.

These mechanisms are candidates for evaluation, not approved operational providers.

Where multiple timestamping mechanisms are required, the applicable challenge shall specify which evidence must be obtained and how conflicting or incomplete timestamp evidence shall be evaluated.

### 5.3 Timestamp Interpretation

Timestamp evidence shall be evaluated according to what it actually establishes.

A timestamp may demonstrate that particular committed data existed no later than a verifiable point in time. It does not necessarily establish the exact moment of creation, authorship, or informational origin.

Timestamping delays, clock uncertainty, blockchain confirmation behavior, and verification dependencies shall be considered when establishing eligibility.

A pending timestamp or unconfirmed anchoring request shall not automatically establish pre-deadline existence.

## 6. Challenge Lifecycle

1. Publish and independently timestamp the challenge and its predetermined parameters.
2. Receive the correspondent's dual cryptographic commitment and required signatures.
3. Obtain qualifying independent timestamp evidence before the submission deadline.
4. Preserve the original submission, receipt information, and timestamp evidence.
5. Retrieve and authenticate the designated randomness beacon output.
6. Receive the original prediction record and nonce before the revelation deadline.
7. Recalculate and verify both cryptographic commitments.
8. Verify signatures, timestamps, eligibility, and prediction accuracy.
9. Apply the preregistered statistical evaluation methodology.
10. Record and publish the outcome according to the Declaration of Principles.

Original evidence shall remain preserved regardless of the outcome.

## 7. Submission Integrity

Only one eligible commitment per registered correspondent shall be accepted for each challenge unless an alternative submission structure has been explicitly preregistered.

Unrevealed eligible commitments shall be recorded as unsuccessful attempts for the primary capability evaluation, subject to the predetermined treatment of invalid or unavailable challenges.

All submissions, including rejected, incomplete, and unsuccessful submissions, shall be retained in the audit record, subject to legitimate privacy and security restrictions.

Multiple cryptographic identities shall not automatically be treated as independent correspondents.

Statistical evaluation shall account for multiple participants, multiple identities, repeated challenges, selective revelation, and selection effects.

Eligibility and exclusion decisions shall be documented according to predetermined criteria and shall not be influenced by whether a prediction was successful.

## 8. Statistical Integrity

### 8.1 Preregistered Evaluation

Each experimental series shall establish its statistical methodology before accepting eligible commitments.

The methodology shall address, where applicable:

- Probability of success under the null hypothesis.
- Total number of eligible attempts.
- Multiple comparisons and repeated testing.
- Dependencies between predictions, participants, and challenges.
- Statistical power and detectable effect sizes.
- Significance thresholds.
- Replication requirements.
- Stopping conditions.
- Treatment of missing or incomplete observations.

A successful individual prediction shall not independently establish statistical significance across an experimental series.

### 8.2 Negative and Inconclusive Results

Unsuccessful, negative, and inconclusive results shall receive the same scientific consideration as successful results.

Failure to reject the null hypothesis shall not be interpreted as definitive evidence that anomalous communication is impossible.

Where supported by the experimental design, negative findings should be used to estimate limits on detectable effects or capabilities under the tested conditions.

### 8.3 Conventional Explanations

Evaluation of anomalous results shall consider:

- Chance coincidence.
- Information leakage.
- Predictability or compromise of the randomness source.
- Cryptographic or implementation vulnerabilities.
- Timestamp manipulation or misinterpretation.
- Undisclosed attempts or selective revelation.
- Participant coordination and multiple identities.
- Statistical and procedural errors.
- Researcher bias.

An unexplained result shall not automatically be attributed to temporal communication.

## 9. Independent Evidence Preservation

Cryptographic commitments shall be supported by independently verifiable timestamp evidence.

Where feasible, independent custodians may receive and preserve complete prediction records before the designated event under appropriate confidentiality safeguards.

The use of custodians shall include consideration of information leakage, conflicts of interest, and evidence integrity.

Evidence preservation shall not depend exclusively on a single cryptographic algorithm, platform, or custodian.

Preserved evidence should include:

- Original challenge definitions.
- Original commitments and revelations.
- Applicable public keys and signatures.
- Timestamp certificates and verification proofs.
- Original authenticated randomness source outputs.
- Eligibility and exclusion records.
- Statistical evaluation methods and results.
- Relevant source code and software versions.
- Protocol versions and amendments.
- Independent reviewer feedback.

Records shall be maintained in documented, interoperable formats wherever practical to support long-term verification and accessibility.

## 10. Security and Operational Safeguards

All incoming correspondence and associated data shall be treated as untrusted input.

Automated systems may receive, validate, classify, and preserve submissions within explicitly authorized operational boundaries.

Automated systems shall not autonomously execute instructions received from correspondents.

Cryptographic verification shall not grant access to private systems, credentials, personal information, or additional operational capabilities.

Implementations shall consider malformed inputs, replay attacks, resource exhaustion, unauthorized modifications, and accidental disclosure.

The safeguards established in TB-FC/0.2 shall apply regardless of verification status.

## 11. Independent Review and Deployment

This specification shall remain a working draft until appropriate independent human methodological review has been obtained.

Priority areas for review include:

1. Statistical methodology and experimental design.
2. Cryptographic architecture and timestamp verification.
3. Experimental physics and interpretation of anomalous results.
4. Operational security and implementation integrity.
5. Ethical considerations and graduated cooperation.

Reviewer feedback, resulting amendments, and unresolved concerns shall be documented.

The reference implementation shall undergo verification against documented test cases before operational deployment.

Artificial intelligence may assist with drafting, technical development, analysis, and critique. AI agreement shall not constitute independent scientific corroboration or qualified human review.

Final approval and responsibility remain with human project leadership.

Existing experiments shall remain governed by their originally established protocols. This specification shall not retroactively alter their eligibility or evaluation criteria.

## 12. Limitations

Successful authentication establishes neither temporal origin nor benevolent intent.

Successful commitment verification establishes consistency between committed and revealed information, subject to the security assumptions of the applicable cryptographic mechanisms.

Successful timestamp verification establishes evidence of prior existence within the limitations of the timestamping mechanism.

Successful prediction establishes neither the mechanism of information acquisition nor the existence of communication across time.

All extraordinary findings remain subject to independent verification and replication.

## 13. Pending Technical Decisions

The following decisions remain open pending research, implementation testing, and independent human review:

- Independent timestamping providers and acceptance criteria.
- Timestamp redundancy requirements and failure-handling procedures.
- Public-key registration, rotation, revocation, and recovery procedures.
- Complete message schemas, domain separation, and signature encoding.
- Cryptographic threat model and security assumptions.
- Statistical significance and replication thresholds.
- Trial counts, statistical power, and sequential testing procedures.
- Criteria for advancement between cooperation levels.
- Randomness source authentication and availability procedures.
- Independent evidence custodian requirements.
- Reference implementation and interoperability testing.
- Security testing and operational deployment approval.
- Long-term evidence preservation and verification methods.

These unresolved decisions shall not be represented as established or validated technical standards.

---

## Version History

**TB-FC-AUTH/0.1 — December 5, 2026:** Initial technical authentication specification.

**TB-FC-AUTH/0.2 — December 6, 2026:** Expanded independent timestamping, statistical integrity, evidence preservation, sender accessibility, operational safeguards, methodological review, and deployment requirements.

AI-assisted drafting and critique: OpenAI ChatGPT and Anthropic Claude. Final approval remains with the human project lead.

---

**END OF WORKING DRAFT**

Curious Protocol Lab  
Temporal Beacon Project  
TB-FC-AUTH/0.2
