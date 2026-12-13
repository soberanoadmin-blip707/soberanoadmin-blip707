# OMNEXIS — Public Evidence & Maturity Register

**Document class:** Public project status  
**Classification:** Research & Development / Pre-production  
**Maintainer:** Daniel Arcane

## Purpose

This register prevents architectural intent, implementation, execution, testing, deployment, and verification from being conflated.

## Evidence policy

A claim may be described as VERIFIED only when a reviewer can inspect the relevant artifact and reproduce the result in a defined environment.

A passing build is not proof of runtime correctness. A test result is not proof of production readiness. A deployment event is not proof of operational integrity.

## Current public disclosure

- The OMNEXIS architecture and its component responsibilities are documented.
- The core implementation repositories are private.
- PostgreSQL-backed Reality Ledger production readiness has not been established by this public package.
- Registry and authorization controls require reproducible integration evidence before being described as production verified.
- The public demonstration is available at https://omnexis.base44.app.
- No claim is made here that the complete OMNEXIS architecture is deployed or production-ready.

## Evidence required before maturity upgrades

| Claim | Minimum evidence |
|---|---|
| IMPLEMENTED | Source path, commit, and reviewable implementation |
| EXECUTED | Run identifier, environment, timestamp, and output |
| TESTED | Test definition, command, result, and environment |
| VERIFIED | Independent reproduction, expected result, and preserved evidence |
| DEPLOYED | Provider deployment identifier and target environment |
| ACTIVE | Health/operational evidence over a defined observation window |

## Required next proof milestones

1. Validate the Reality Ledger migration and constraints against a real PostgreSQL 16 instance.
2. Demonstrate append-only enforcement and restart continuity.
3. Demonstrate atomic behavior under concurrent operations.
4. Demonstrate tenant isolation and least-privilege database roles.
5. Re-run end-to-end tests from a clean, documented environment.
6. Publish sanitized evidence artifacts and immutable references.
7. Obtain independent review before changing any component to VERIFIED.

## Change control

Every update to this register should include a date, commit reference, evidence location, reviewer, and explicit state transition.
