"""
JSONField Practice
==================

Demonstrates how to:
1. Store flexible metadata in a Document.
2. Filter documents by JSON text values.
3. Filter documents by JSON numeric values.
4. Search using an exact JSON object.
5. Clean up temporary practice records.
"""

from django.contrib.auth import get_user_model
from documents.models import Document


def run_jsonfield_practice():
    User = get_user_model()
    author = User.objects.first()

    if author is None:
        print("No users found. Please create a user first.")
        return

    print("\n1. CREATE DOCUMENTS WITH JSON METADATA")

    test_documents = [
        {
            "title": "JSON Beginner Tutorial",
            "slug": "json-beginner-practice",
            "metadata": {
                "difficulty": "beginner",
                "reading_time": 5,
                "language": "English",
            },
        },
        {
            "title": "JSON Advanced Tutorial",
            "slug": "json-advanced-practice",
            "metadata": {
                "difficulty": "advanced",
                "reading_time": 15,
                "language": "English",
            },
        },
    ]

    created_documents = []

    try:
        for item in test_documents:
            document = Document.objects.create(
                title=item["title"],
                slug=item["slug"],
                body="Temporary JSONField practice document.",
                author=author,
                metadata=item["metadata"],
            )
            created_documents.append(document)
            print(f"Created: {document.title}")

        print("\n2. FILTER BY JSON TEXT VALUE")

        beginner_documents = Document.objects.filter(
            metadata__difficulty="beginner",
            slug__in=[
                "json-beginner-practice",
                "json-advanced-practice",
            ],
        )

        for document in beginner_documents:
            print(document.title, "-", document.metadata["difficulty"])

        print("\n3. FILTER BY JSON NUMERIC VALUE")

        short_documents = Document.objects.filter(
            metadata__reading_time__lte=5,
            slug__in=[
                "json-beginner-practice",
                "json-advanced-practice",
            ],
        )

        for document in short_documents:
            print(document.title, "-", document.metadata["reading_time"], "minutes")

        print("\n4. FILTER BY EXACT JSON OBJECT")

        exact_metadata = {
            "difficulty": "beginner",
            "reading_time": 5,
            "language": "English",
        }

        exact_matches = Document.objects.filter(
            metadata=exact_metadata,
            slug="json-beginner-practice",
        )

        for document in exact_matches:
            print("Exact match:", document.title)

    finally:
        print("\n5. CLEAN UP TEMPORARY DOCUMENTS")

        deleted_count, _ = Document.objects.filter(
            slug__in=[
                "json-beginner-practice",
                "json-advanced-practice",
            ]
        ).delete()

        print("Temporary documents deleted:", deleted_count)


if __name__ == "__main__":
    run_jsonfield_practice()
