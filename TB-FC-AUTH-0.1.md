# Temporal Beacon — Technical Authentication Specification

**Organization:** Curious Protocol Lab  
**Protocol:** TB-FC-AUTH/0.1  
**Date:** December 5, 2026  
**Status:** Working draft  
**Governing document:** Declaration of Principles v1.1  
**Parent protocol:** TB-FC/0.1

## 1. Purpose

Establish a secure, reproducible, and independently verifiable framework for authenticating correspondents and evaluating claims of anomalous informational capabilities.

Cryptographic authentication establishes continuity of key control, not identity, origin, intent, or trustworthiness.

## 2. Cryptographic Standards

### 2.1 Dual commitments

Every cryptographic prediction commitment shall contain both:

- SHA-256
- SHA3-512

Both hashes shall be calculated independently over the same canonical prediction record.

Both must match upon revelation.

### 2.2 Hybrid digital signatures

Authenticated correspondence shall use:

- Ed25519
- ML-DSA-65

Both signatures shall cover the same canonical message and must verify against the correspondent's registered public keys.

Private keys shall never be disclosed.

### 2.3 Cryptographic agility

Cryptographic standards may be amended prospectively through documented protocol revisions.

No algorithm shall be assumed permanently secure. Changes shall not retroactively alter experimental eligibility or evaluation criteria.

## 3. Challenge Definition

Each challenge shall establish:

- Unique challenge identifier.
- Independently operated randomness source.
- Exact target pulse identifier.
- Submission deadline in UTC.
- Revelation deadline in UTC.
- Prediction format and scoring criteria.
- Eligibility requirements.
- Statistical evaluation methodology.

All parameters shall be established before accepting commitments.

## 4. Prediction Record

Each prediction record shall contain:

- Protocol version.
- Challenge identifier.
- Correspondent identifier.
- Predicted output.
- Random 256-bit nonce.

Records shall use UTF-8 encoded JSON, canonicalized according to RFC 8785.

Binary values shall use lowercase hexadecimal encoding.

The nonce shall be generated using a cryptographically secure random number generator.

## 5. Challenge Lifecycle

1. Publish the challenge and its predetermined parameters.
2. Receive the correspondent's dual cryptographic commitment and required signatures.
3. Obtain independent timestamp evidence before the submission deadline.
4. Preserve the original submission and timestamp evidence.
5. Retrieve and authenticate the designated randomness beacon output.
6. Receive the original prediction record and nonce before the revelation deadline.
7. Recalculate and verify both cryptographic commitments.
8. Verify signatures, timestamps, eligibility, and prediction accuracy.
9. Record and publish the outcome according to the Declaration of Principles.

## 6. Submission Integrity

Only one eligible commitment per registered correspondent shall be accepted for each challenge.

Unrevealed commitments shall be recorded as unsuccessful attempts.

All submissions, including rejected and unsuccessful submissions, shall be retained in the audit record.

Statistical evaluation shall account for multiple participants, multiple identities, repeated challenges, and selection effects.

## 7. Independent Evidence Preservation

Cryptographic commitments shall be supported by independently verifiable timestamp evidence.

Where feasible, independent custodians may receive and preserve complete prediction records before the designated event under appropriate confidentiality safeguards.

Evidence preservation shall not depend exclusively on a single cryptographic algorithm, platform, or custodian.

## 8. Limitations

Successful authentication establishes neither temporal origin nor benevolent intent.

Successful prediction establishes neither the mechanism of information acquisition nor the existence of communication across time.

All extraordinary findings remain subject to independent verification and replication.

## 9. Pending Technical Decisions

- Independent timestamping providers and acceptance criteria.
- Public-key registration and rotation procedures.
- Complete message schemas and signature encoding.
- Statistical significance and replication thresholds.
- Criteria for advancement between cooperation levels.
- Reference implementation and interoperability testing.

---

**END OF WORKING DRAFT**

Curious Protocol Lab  
Temporal Beacon Project  
TB-FC-AUTH/0.1
