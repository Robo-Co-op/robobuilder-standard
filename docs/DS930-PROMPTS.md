# DS-930-informed prompt cards for Robo Builder

Original, English-language working prompts adapted to the Robo Builder workflow from the topics in [Digital Agency DS-930 v1.0, 2026-12-17](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf), section 2.2. These are not verbatim excerpts, a separate lifecycle or a certification. Use with the project's actual OS version and policies. The guide is informative; client/organization-specific rules still apply.

## Common task envelope

Before any card, supply only authorized inputs: goal and context, target files/records, permitted tools/data and forbidden operations, acceptance conditions, risk, budget/time cap, and expected output/evidence. Use synthetic or properly sanitized material. Do not insert secrets, actual production/customer data or disallowed information. State what is unknown and ask the named decision-maker before crossing a gate. Research/plan first, obtain human agreement, then implement only approved scope and verify. Stop on repeat failure, unresolved requirements, permission/scope change or cap reached. Never bypass the host's technical permission boundaries.

The 22 IDs below are local navigation labels. For the TDD sequence, use P08 and P14 together: a person confirms expected results before implementation, and a distinct reviewer later evaluates acceptance evidence. P15 explicitly separates diagnosis from approved repair. P22 covers context handoff. Choose existing Robo Builder skills instead of inventing 22 standalone ones.

## P01 — Opportunity brief

**State:** DEFINE | **Source topic:** §2.2.2(1) | **Existing skill:** `/robobuilder:to-prd`

Given the approved problem notes and affected groups, map the current workflow to the desired outcome. Propose candidate metrics, access needs, foreseeable harms, exclusions and questions. Separate verified facts from assumptions; return a decision-ready Markdown brief.

## P02 — Comparable solutions

**State:** DEFINE | **Source topic:** §2.2.2(2) | **Existing skill:** `/robobuilder:zoom-out`

Research relevant public implementations for the approved problem. Compare approach, constraints, verified sources and transferability. Omit unverified statistics; distinguish research findings from suggestions and ask a human to check citations.

## P03 — Go/no-go options

**State:** DEFINE | **Source topic:** §2.2.2(3) | **Existing skill:** `/robobuilder:plan-eng-review`

Compare feasible paths including no-build against the agreed budget, timeline, security and accessibility constraints. Give cost assumptions, trade-offs, risks and a recommendation for owner decision; do not authorize spending.

## P04 — Requirements interview

**State:** DEFINE | **Source topic:** §2.2.3(1) | **Existing skill:** `/robobuilder:grill-with-docs`

Interview the owner in small batches. Clarify user groups, information flows, edge cases, excluded work and nonfunctional targets including performance, reliability, accessibility, migration and maintenance. Draft requirements and unresolved decisions; stop for signoff.

## P05 — User journeys

**State:** DEFINE | **Source topic:** §2.2.3(2) | **Existing skill:** `/robobuilder:to-prd`

Translate the approved brief into user goals, value, harms to avoid and exception journeys (including assistive-technology users). Tag each story with an ID and uncertainty; ask the product owner to confirm.

## P06 — Requirement review

**State:** DEFINE | **Source topic:** §2.2.3(3) | **Existing skill:** `/robobuilder:grill`

Inspect the requirement set for contradictions, ambiguous quantifiers, missing error/permission behavior and untestable claims. Return IDs, evidence, stakeholder and focused question, not invented decisions.

## P07 — Acceptance criteria

**State:** DEFINE | **Source topic:** §2.2.3(4) | **Existing skill:** `/robobuilder:to-issues`

For each story ID, propose observable precondition/action/result scenarios, including invalid input and unauthorized paths. Identify the human who must confirm expected outcomes; do not implement until approved.

## P08 — Test design

**State:** DESIGN | **Source topic:** §2.2.4(1) | **Existing skill:** `/robobuilder:tdd`

From the approved specification, construct a test matrix with traceable IDs: success, boundaries, authorization, failures, concurrency and adversarial input where relevant. Mark unknown expected outcomes and request domain-owner confirmation.

## P09 — Architecture and ADR

**State:** DESIGN | **Source topic:** §2.2.4(2) | **Existing skill:** `/robobuilder:plan-eng-review`

Compare two or three designs using the same constraints and data-flow boundaries; include operations, security, cost assumptions, migration and failure modes. Draft ADR with decision status proposed and consequences. Wait for Tech Lead decision.

## P10 — Threat analysis

**State:** DESIGN | **Source topic:** §2.2.4(3) | **Existing skill:** `/robobuilder:cso`

From the authorized architecture and sanitized data flow, identify assets, trust boundaries, threats, impact and defensive mitigations; list residual risks, evidence and owners. No production probes or sensitive data collection.

## P11 — Machine-readable design audit

**State:** DESIGN | **Source topic:** §2.2.4(4) | **Existing skill:** `/robobuilder:blueprint-sync`

Read the approved docs and locate missing IDs, versions, owner, assumptions, unclear tables or visual-only information. Propose text equivalents and canonical source links without redefining requirements. Return gaps by location.

## P12 — Impact analysis

**State:** DESIGN | **Source topic:** §2.2.5(1) | **Existing skill:** `/robobuilder:zoom-out`

In read-only mode, inspect the relevant code, callers, schemas, external boundaries and test coverage. Link file locations, distinguish observed impacts from hypotheses, and list missing evidence. Do not edit.

## P13 — Implementation plan

**State:** ISSUE | **Source topic:** §2.2.5(2) | **Existing skill:** `/robobuilder:to-issues`

Draft a scoped plan with file changes, reversible vertical slices, acceptance IDs, exact verification commands and risk/rollback implications. List approvals and unknowns; await explicit signoff before edits.

## P14 — Implement approved TDD slice

**State:** TEST/BUILD | **Source topic:** §2.2.5(3) | **Existing skill:** `/robobuilder:tdd`

Use the human-approved test expectations for the current slice. Demonstrate the test fails for the intended reason; implement the smallest general solution without changing the oracle or hardcoding input values. Re-run tests and report commands/results. Stop on unexpected scope or failed limits.

## P15 — Diagnose and fix defect

**State:** TEST/BUILD | **Source topic:** §2.2.5(4) | **Existing skill:** `/robobuilder:diagnose`

Stage 1: inspect sanitized evidence; reproduce and record red test, candidate cause and alternatives. PAUSE for human approval. Stage 2 only after approval: apply scoped fix, rerun reproduction and regression tests, report cause/evidence. Stop if the approved plan no longer fits.

## P16 — Requirements verification

**State:** REVIEW | **Source topic:** §2.2.6(1) | **Existing skill:** `/robobuilder:diff-review`

In a separate review session from the maker, compare the actual diff and tests to each acceptance ID. Classify covered, partly covered, missing, or unapproved behavior; cite file/test evidence and unresolved risks. Do not mark approved on the reviewer's behalf.

## P17 — Code/security review

**State:** REVIEW | **Source topic:** §2.2.6(2) | **Existing skill:** `/robobuilder:cross-review`

Independently examine correctness, access control, input safety, secret handling, tests, performance, accessibility and third-party licence impact. Return prioritized findings with locations, evidence and suggested fixes; recheck changes, no self-approval.

## P18 — Independent counterexample hunt

**State:** REVIEW | **Source topic:** §2.2.6(3) | **Existing skill:** `/robobuilder:grill`

Try to falsify approved behavioral properties using edge cases, races, duplication, degraded dependencies and malformed input in the test environment. Explain expected vs observed behavior and propose minimal reproductions; flag uncertainty.

## P19 — Characterization tests

**State:** DESIGN/TEST | **Source topic:** §2.2.9(1) | **Existing skill:** `/robobuilder:tdd`

Before refactoring, capture representative externally observable existing outcomes using synthetic inputs. Label observed behavior as current rather than necessarily correct. Ask the domain owner to approve the preserved behaviors; show baseline test results.

## P20 — Release notes

**State:** STAGE | **Source topic:** §2.2.9(2) | **Existing skill:** `/robobuilder:ship`

From reviewed PRs for the exact candidate artifact, draft plain-language user changes and operator notes including migrations, settings, known limitations and rollback. Mark unknowns; do not perform a release.

## P21 — Incident triage

**State:** OPERATE | **Source topic:** §2.2.9(3) | **Existing skill:** `/robobuilder:diagnose`

Analyze authorized redacted logs, rank plausible causes by evidence and list safe tests to distinguish them. Offer containment and remediation options for the incident owner; do not execute production actions or disclose sensitive evidence.

## P22 — Session handoff

**State:** ANY | **Source topic:** §2.2.1(3) | **Existing skill:** `/robobuilder:handoff`

Prepare a short continuation note with approved objective, completed work/evidence, next steps, decisions/unknowns, branch/PR links and pending approvals. Reference access-controlled records instead of copying sensitive input or secrets.
