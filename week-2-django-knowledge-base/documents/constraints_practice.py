
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction

from documents.models import Category, Tag, Document


User = get_user_model()


def test_constraint(description, create_record):
    """Test whether PostgreSQL rejects an invalid record."""
    try:
        with transaction.atomic():
            create_record()
    except IntegrityError:
        print(f"PASS: {description} was rejected by PostgreSQL.")
    else:
        print(f"FAIL: {description} was accepted unexpectedly.")


def run():
    print("\n=== Database Constraints Practice ===\n")

    # Find an existing user for the document tests.
    user = User.objects.first()

    if user is None:
        print("ERROR: No user exists. Cannot test document constraints.")
        return

    # Test 1: Case-insensitive category uniqueness.
    category = Category.objects.create(name="Constraint Demo Category")

    test_constraint(
        "Duplicate category with different capitalization",
        lambda: Category.objects.create(name="constraint demo category"),
    )

    # Test 2: Case-insensitive tag uniqueness.
    tag = Tag.objects.create(name="Constraint Demo Tag")

    test_constraint(
        "Duplicate tag with different capitalization",
        lambda: Tag.objects.create(name="constraint demo tag"),
    )

    # Test 3: Empty document title.
    test_constraint(
        "Document with an empty title",
        lambda: Document.objects.create(
            title="",
            slug="constraint-empty-title-test",
            body="This is a test body.",
            author=user,
        ),
    )

    # Test 4: Empty document body.
    test_constraint(
        "Document with an empty body",
        lambda: Document.objects.create(
            title="Constraint Test Document",
            slug="constraint-empty-body-test",
            body="",
            author=user,
        ),
    )

    # Remove the temporary records.
    category.delete()
    tag.delete()

    print("\nTemporary test records cleaned up.")
    print("=== Practice Complete ===\n")


run()
