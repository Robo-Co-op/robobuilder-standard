# DS-930-informed development evidence checklists

Five reusable forms adapted from [DS-930 v1.0, section 2.4](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf). Use with the project OS gates and organizational/customer requirements. These are templates, not completed assessments, legal interpretations or proof of certification.

For each item enter PASS / BLOCKED / N/A with evidence link, owner and date; N/A needs a reason and reviewer confirmation. Missing applicable evidence is BLOCKED. Store only safe metadata in issues/PRs; keep any sensitive evidence in approved access-controlled storage. Use existing tracker, CI, approval and test records instead of creating duplicate logs.

## A — Project readiness

**When:** before AI use and before the issue is ready to implement. **Owner:** project owner and security/technical owner.

- [ ] A01 — Document allowed AI tool/model/account, organization-controlled identity, endpoint, processing/retention/training constraints and approval record.
- [ ] A02 — Record input classes, permitted scope, synthetic/masked data approach and disallowed inputs; for customer work confirm applicable authorization and contract conditions.
- [ ] A03 — Record team roles, reviewer, training, scope, acceptance criteria, AI budget and review/stop thresholds.
- [ ] A04 — Demonstrate restricted workspace, token scopes, sandbox/egress and no direct production access or permission bypass. Test denial using a harmless synthetic action.
- [ ] A05 — Validate allowed external tools, MCP servers, Skills and dependencies; review source, access and data destination.
- [ ] A06 — Verify branch/PR protection or recorded exception, CI plan (SAST, dependency/secret scanning, tests), approved inventory and ongoing vulnerability monitoring where applicable.
- [ ] A07 — Record sanitized AI-use log format/location, owner, access and retention; where outsourced, verify approved tools, input limits, responsibilities, IP/delivery and incident contact through the relevant contract reviewer.
- [ ] A08 — Link human approval and any time-limited evaluation approval (E).

## B — Release readiness

**When:** merge review and before deployment. **Owner:** independent reviewer, security owner and release role.

- [ ] B01 — Linked issue/PR/commit; acceptance coverage with owner-confirmed expected results and red/green evidence (or reviewed inapplicability).
- [ ] B02 — Independent reviewer checks the spec and actual change, including abnormal/permission behaviors, test effectiveness, and no unapproved test changes.
- [ ] B03 — Required scans/CI on candidate SHA; relevant SBOM and cryptographic inventory, licence/dependency checks, vulnerabilities resolved or formally dispositioned. No unresolved release-blocking finding.
- [ ] B04 — For user-facing changes, representative workflow, accessibility checks and independent functional QA.
- [ ] B05 — For relevant web/data features, auth and tenant isolation, intended exposure, validation, migration reconciliation, backup and restore/rollback evidence.
- [ ] B06 — Versioned deliverables and sanitized AI-use record, test results, source/third-party provenance as applicable; no secrets or real customer data in development artifacts.
- [ ] B07 — Exact reviewed candidate staged and smoke/E2E checked; rollback tested as required; approval, restricted deploy identity, monitoring and incident contact recorded.
- [ ] B08 — Do not directly deploy or operate production from an AI coding session. Follow the project's approved release workflow; mark missing evidence BLOCKED.

## C — AI-related incident

**When:** suspected unauthorized disclosure, unsafe AI action, compromised external integration, or AI-generated defect with material impact. **Owner:** incident/security owner.

- [ ] C01 — Suspend affected AI use, contain affected identity or environment through an authorized responder; record timestamps and impact.
- [ ] C02 — Preserve appropriate evidence in restricted storage; avoid copying secrets/data to the issue or prompt.
- [ ] C03 — Notify accountable security, project and applicable client owners; privacy/legal owners determine required notifications.
- [ ] C04 — Investigate verified facts versus hypotheses; identify root cause, affected assets and corrective action.
- [ ] C05 — Validate containment/remediation and rollback/recovery; document approval before affected AI use resumes.
- [ ] C06 — File follow-up issues and revise permissions, training or tests; close only with evidence.

## D — AI-readable artifacts

**When:** design, meaningful specification change and review. **Owner:** artifact owner and independent reviewer.

- [ ] D01 — Canonical document ID, version, owner, approval status and relationships.
- [ ] D02 — Explicit scope, assumptions, constraints, dependencies, non-goals, exceptions and unresolved questions.
- [ ] D03 — Machine-readable headings, tables and contract definitions; no essential semantics conveyed only by visuals/colors. Provide labels and text alternative for diagrams.
- [ ] D04 — Tables have stable row IDs/units; spreadsheet calculations are traceable; slides have accessible text/notes for important diagrams.
- [ ] D05 — ADRs include rationale, alternatives, consequences and AI contribution if relevant.
- [ ] D06 — Verify the intended AI environment actually reads the artifacts correctly, using authorized data only. Shared agent instructions are version-controlled; managed permissions are not delegated to prose.

## E — Limited tool trial

**When:** a previously unapproved tool is proposed for a low-risk trial; do not use it pending authorization. **Owner:** project and security owner.

- [ ] E01 — Name tool/provider/endpoint, goal, project, duration, owner and budget.
- [ ] E02 — Specify public or synthetic-only inputs; no production data or secrets, no access to confidential repos/accounts.
- [ ] E03 — Review data processing/retention/training, terms/licence, identity and security risks; document limited allowlist and isolation.
- [ ] E04 — Establish restricted runtime and egress, termination and deletion/return steps; no external side effects or deployment.
- [ ] E05 — Obtain written time-limited approval; document outcome; revoke trial access or re-approve through A before expanding scope.

## AI-use record (minimal form)

```yaml
change_id: "<issue/PR/commit>"
date: "<ISO date>"
operator: "<accountable operator>"
tool_model_version: "<approved tool/model/version or unknown>"
purpose_and_stage: "<allowed purpose>"
input_class: "<class only; not input contents>"
adopted_output: "<safe summary or link>"
approval_ref: "<approved record link>"
verification_ref: "<independent reviewer / CI link>"
dependency_license_ref: "<record or reviewed N/A>"
exception_ref: "<approved record or none>"
```

Use the applicable project policies and actual contract for retention and incident reporting; never represent these forms as government certification.
