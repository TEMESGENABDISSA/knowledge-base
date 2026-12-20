# Optional Challenge 5: Database Constraints

## 1. Overview

This challenge demonstrates how to use Django database constraints to protect data integrity in the Knowledge Base application.

The implementation uses PostgreSQL constraints through Django's ORM.

## 2. Constraints Implemented

### Case-insensitive category uniqueness

Added the constraint `category_name_ci_unique`.

It prevents category names that differ only by capitalization from being stored together.

Example:

- `Python` — allowed.
- `python` — rejected if `Python` already exists.

### Case-insensitive tag uniqueness

Added the constraint `tag_name_ci_unique`.

It applies the same protection to tag names.

Example:

- `Django` — allowed.
- `django` — rejected if `Django` already exists.

### Document content validation

Added the constraint `document_content_not_empty`.

It prevents documents from being stored with an empty title or an empty body.

This database constraint rejects empty strings. It does not reject strings containing only whitespace.

## 3. Implementation

The constraints were added to the models in `documents/models.py`.

The implementation uses:

- `models.UniqueConstraint()`
- `Lower("name")`
- `models.CheckConstraint()`
- `models.Q()`

The existing unique constraints on category names, tag names, and document slugs were preserved.

## 4. Migration

Generated and applied migration:

`0005_category_category_name_ci_unique_and_more.py`

The migration created three database constraints:

1. `category_name_ci_unique`
2. `document_content_not_empty`
3. `tag_name_ci_unique`

## 5. Testing

Created:

`documents/constraints_practice.py`

The practice script tested four invalid database operations.

| Test | Expected result | Actual result |
|---|---|---|
| Duplicate category with different capitalization | Rejected | PASS |
| Duplicate tag with different capitalization | Rejected | PASS |
| Document with empty title | Rejected | PASS |
| Document with empty body | Rejected | PASS |

All four tests passed.

Temporary test records were deleted after testing.

## 6. Verification

The following commands completed successfully:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations documents
```

Results:

- No Django system-check errors.
- No missing migrations.
- All five documents app migrations applied successfully.

## 7. Conclusion

This challenge strengthens the Knowledge Base application's data integrity.

PostgreSQL now prevents case-insensitive duplicate category and tag names and rejects documents with empty titles or bodies.

The constraints provide database-level protection even when data is inserted outside the normal application forms.