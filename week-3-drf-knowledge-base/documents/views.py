from django.shortcuts import render
from django.contrib.postgres.search import (
    SearchHeadline,
    SearchQuery,
    SearchRank,
    SearchVector,
)
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Document, Category, Tag
from .serializers import (
    DocumentSerializer,
    CategorySerializer,
    TagSerializer,
)
from .filters import DocumentFilter


def document_list(request):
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
    search_text = request.GET.get("q", "").strip()

    documents = Document.objects.none()

    if search_text:
        search_vector = (
            SearchVector("title", weight="A", config="english")
            + SearchVector("body", weight="B", config="english")
        )

        search_query = SearchQuery(
            search_text,
            search_type="websearch",
            config="english"
        )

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


# TASK 4: CRUD API ENDPOINTS

# TASK 5: DOCUMENT FILTERING

# TASK 6: SEARCH AND ORDERING

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all().order_by("id")
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_class = DocumentFilter
    search_fields = ["title", "body", "tags__name"]
    ordering_fields = ["title", "created_at", "views"]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("id")
    serializer_class = CategorySerializer


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all().order_by("id")
    serializer_class = TagSerializer
