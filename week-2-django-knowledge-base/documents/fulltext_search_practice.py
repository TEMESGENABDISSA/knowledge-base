
"""
PostgreSQL Full-Text Search Practice

Demonstrates:
1. Searching document titles and bodies.
2. Searching with multiple terms.
3. Ranking results by relevance.
4. Highlighting matching text.
5. Cleaning up temporary test documents.
"""

from django.contrib.auth import get_user_model
from django.contrib.postgres.search import (
    SearchHeadline,
    SearchQuery,
    SearchRank,
    SearchVector,
)

from documents.models import Document


def run_fulltext_search_practice():
    User = get_user_model()
    author = User.objects.first()

    if author is None:
        print("No users found. Please create a user first.")
        return

    test_slugs = [
        "fts-practice-main",
        "fts-practice-secondary",
    ]

    try:
        print("\n1. CREATE TEMPORARY TEST DOCUMENTS")

        main_doc = Document.objects.create(
            title="Django and Python Database Guide",
            slug=test_slugs[0],
            body=(
                "This guide explains Django, Python programming, "
                "database design, and technical support."
            ),
            author=author,
            keywords=["django", "python", "database"],
        )

        secondary_doc = Document.objects.create(
            title="Backend Support Notes",
            slug=test_slugs[1],
            body="This document discusses Django backend development.",
            author=author,
        )

        print("Created:", main_doc.title)
        print("Created:", secondary_doc.title)

        print("\n2. SEARCH DOCUMENT TITLES AND BODIES")

        search_vector = (
            SearchVector("title", weight="A", config="english")
            + SearchVector("body", weight="B", config="english")
        )

        search_terms = [
            "Django",
            "Python",
            "database",
            "technical support",
        ]

        for term in search_terms:
            query = SearchQuery(
                term,
                search_type="websearch",
                config="english",
            )

            results = (
                Document.objects
                .filter(slug__in=test_slugs)
                .annotate(search=search_vector)
                .filter(search=query)
                .order_by("slug")
            )

            titles = list(results.values_list("title", flat=True))

            print(f"\nSearch: {term}")
            print("Matching documents:", titles)

            assert main_doc.title in titles, (
                f"Expected document not found for: {term}"
            )

        print("\n3. RANK RESULTS BY RELEVANCE")

        query = SearchQuery(
            "Django",
            search_type="websearch",
            config="english",
        )

        ranked_results = list(
            Document.objects
            .filter(slug__in=test_slugs)
            .annotate(
                search=search_vector,
                rank=SearchRank(search_vector, query),
            )
            .filter(search=query)
            .order_by("-rank")
        )

        for document in ranked_results:
            print(
                document.title,
                "- Relevance:",
                round(document.rank, 4),
            )

        assert ranked_results[0].slug == test_slugs[0], (
            "The title match should rank above the body-only match."
        )

        print("\n4. HIGHLIGHT MATCHING WORDS")

        highlighted_results = (
            Document.objects
            .filter(slug__in=test_slugs)
            .annotate(
                search=search_vector,
                headline=SearchHeadline(
                    "body",
                    query,
                    config="english",
                    start_sel="[",
                    stop_sel="]",
                ),
            )
            .filter(search=query)
        )

        for document in highlighted_results:
            print(document.title)
            print("Preview:", document.headline)

        print("\nALL FULL-TEXT SEARCH TESTS PASSED.")

    finally:
        print("\n5. CLEAN UP TEMPORARY DOCUMENTS")

        deleted_count, _ = Document.objects.filter(
            slug__in=test_slugs
        ).delete()

        print("Temporary documents deleted:", deleted_count)


if __name__ == "__main__":
    run_fulltext_search_practice()
