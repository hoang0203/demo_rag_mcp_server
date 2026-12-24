# Master Document Policy Rules

## Required Metadata

Every master document must begin with YAML front matter. Metadata is mandatory and
must be present before the document title and body.

### Required Front Matter

Use the following structure for every document:

```yaml
---
doc_id: cs_customer_care_workflow_master
department: customer_service
title: Customer Complaint Intake, Classification, Resolution, and Post-Sale Care Workflow (Master)
version: 1.0
effective_date: 2026-01-01
---
```

### Required Metadata Fields

| Field | Requirement | Example |
| --- | --- | --- |
| `doc_id` | A stable, unique identifier for the document. Use lowercase snake_case and exclude the version suffix. | `cs_customer_care_workflow_master` |
| `department` | The department responsible for issuing the policy. Use a lowercase identifier. | `customer_service` |
| `title` | A clear, human-readable policy title. Include `(Master)` when the document is a master document. | `Customer Complaint Intake, Classification, Resolution, and Post-Sale Care Workflow (Master)` |
| `version` | The document version in `MAJOR.MINOR` format. | `1.0` |
| `effective_date` | The date on which the version becomes effective, in `YYYY-MM-DD` format. | `2026-01-01` |

### Metadata Rules

- Place the opening `---` delimiter on the first line of the file.
- Include all five required fields.
- Do not add duplicate metadata fields.
- Keep `doc_id` stable across versions; change only the version and effective date when a new version replaces the current one.
- Make the `doc_id` match the document filename without the `_v<version>.md` suffix.
- Use lowercase department identifiers such as `hr`, `finance`, `it`, `ops`, or `customer_service`.
- Use a valid `MAJOR.MINOR` version, such as `1.0`, `1.1`, or `2.0`.
- Use a valid ISO date in `YYYY-MM-DD` format.
- Keep metadata values concise and avoid multiline values.

### Reference Examples

The following active policy documents demonstrate the required metadata structure:

- [Customer Care Workflow](../policies/active/customer_service/cs_customer_care_workflow_master_v1.0.md)
- [Annual Leave Policy](../policies/active/hr/hr_annual_leave_master_v1.0.md)
- [Business Trip Expense Policy](../policies/active/finance/fin_business_trip_expense_master_v1.0.md)
- [Data Privacy Policy](../policies/active/it/it_data_privacy_master_v1.0.md)

## Anti-Overlap Principles

### Single Source of Truth

Each topic or policy has only one authoritative source document.

- Each policy must have a unique `policy_code` or `doc_id`.
- Examples: `HR_LEAVE`, `HR_ONBOARDING`, `FIN_EXPENSE`.
- Other documents may reference the source document when necessary.
- Do not copy the original rules into other documents.

### Department Scope

Each master document must be associated with a clearly defined issuing department.

- Example departments: `hr`, `finance`, `it`, `ops`.
- The department must be explicitly recorded in the document metadata.

### Duplicate and Conflict Checks During Ingestion

The ingestion script must check for and warn about the following cases:

- Duplicate `doc_id` or `policy_code` values.
- Multiple chunks with excessive similarity that belong to different documents.
- Content that may duplicate or conflict with the original rules.

## Managing Expired Documents

Do not delete documents from the system.

- When a document is no longer in use or has expired, move it to the [`policies/archive/` folder](../policies/archive/).
- Preserve the document's content and metadata for historical reference.
- Do not overwrite or delete an old document when a new document replaces it.
