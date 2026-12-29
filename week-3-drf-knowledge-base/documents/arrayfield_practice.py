
"""
ArrayField Practice

Demonstrates how to:
1. Store multiple keywords in a PostgreSQL array.
2. Find documents containing specific keywords.
3. Find documents containing any matching keyword.
4. Filter documents by array length.
5. Match an exact array.
6. Clean up temporary records.
"""

from django.contrib.auth import get_user_model
from documents.models import Document


def run_arrayfield_practice():
    User = get_user_model()
    author = User.objects.first()

    if author is None:
        print("No users found. Please create a user first.")
        return

    test_slugs = [
        "arrayfield-python-test",
        "arrayfield-django-test",
    ]

    try:
        print("\n1. CREATE DOCUMENTS WITH ARRAY KEYWORDS")

        python_doc = Document.objects.create(
            title="ArrayField Python Tutorial",
            slug=test_slugs[0],
            body="Learn Python programming.",
            author=author,
            keywords=["python", "programming", "backend"],
        )

        django_doc = Document.objects.create(
            title="ArrayField Django Tutorial",
            slug=test_slugs[1],
            body="Learn Django development.",
            author=author,
            keywords=["django", "python", "web"],
        )

        print("Created:", python_doc.title, python_doc.keywords)
        print("Created:", django_doc.title, django_doc.keywords)

        print("\n2. FIND DOCUMENTS CONTAINING ALL REQUESTED KEYWORDS")

        results = Document.objects.filter(
            slug__in=test_slugs,
            keywords__contains=["python"],
        )

        for document in results:
            print(document.title)

        print("\n3. FIND DOCUMENTS CONTAINING ANY MATCHING KEYWORD")

        results = Document.objects.filter(
            slug__in=test_slugs,
            keywords__overlap=["django", "backend"],
        )

        for document in results:
            print(document.title)

        print("\n4. FILTER DOCUMENTS BY KEYWORD COUNT")

        results = Document.objects.filter(
            slug__in=test_slugs,
            keywords__len=3,
        )

        for document in results:
            print(document.title, "- Keyword count:", len(document.keywords))

        print("\n5. FIND AN EXACT ARRAY MATCH")

        results = Document.objects.filter(
            slug__in=test_slugs,
            keywords__exact=["python", "programming", "backend"],
        )

        for document in results:
            print("Exact match:", document.title)

    finally:
        print("\n6. CLEAN UP TEMPORARY DOCUMENTS")

        deleted_count, _ = Document.objects.filter(
            slug__in=test_slugs
        ).delete()

        print("Temporary documents deleted:", deleted_count)
