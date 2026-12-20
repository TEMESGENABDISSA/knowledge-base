
from django.shortcuts import render
from django.contrib.postgres.search import (
    SearchHeadline,
    SearchQuery,
    SearchRank,
    SearchVector,
)

from .models import Document


def document_list(request):
    # Retrieve the first 10 documents without optimization
    documents = Document.objects.all()[:10]

    context = {
        "documents": documents,
    }

    return render(
        request,
        "documents/document_list.html",
        context
    )


def optimized_document_list(request):
    # Retrieve documents and related data efficiently
    documents = (
        Document.objects
        .select_related("author", "category")
        .prefetch_related("tags")[:10]
    )

    context = {
        "documents": documents,
    }

    return render(
        request,
        "documents/document_list.html",
        context
    )


def document_search(request):
    # Get the search words from the URL.
    search_text = request.GET.get("q", "").strip()

    # Start with an empty result list.
    documents = Document.objects.none()

    if search_text:
        # Give title matches more importance than body matches.
        search_vector = (
            SearchVector("title", weight="A", config="english")
            + SearchVector("body", weight="B", config="english")
        )

        # Interpret the user's input as a web-style search query.
        search_query = SearchQuery(
            search_text,
            search_type="websearch",
            config="english"
        )

        # Search, calculate relevance, and create highlighted previews.
        documents = (
            Document.objects
            .select_related("author", "category")
            .annotate(
                search=search_vector,
                rank=SearchRank(search_vector, search_query),
                headline=SearchHeadline(
                    "body",
                    search_query,
                    config="english",
                    start_sel="[",
                    stop_sel="]"
                )
            )
            .filter(search=search_query)
            .order_by("-rank")[:20]
        )

    context = {
        "search_text": search_text,
        "documents": documents,
    }

    return render(
        request,
        "documents/search_results.html",
        context
    )
