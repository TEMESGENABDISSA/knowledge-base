
from django.shortcuts import render
from django.contrib.postgres.search import (
    SearchHeadline,
    SearchQuery,
    SearchRank,
    SearchVector,
)
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from drf_spectacular.utils import extend_schema, extend_schema_view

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

# TASK 8: API DOCUMENTATION

@extend_schema_view(
    list=extend_schema(
        summary="List documents",
        description=(
            "Returns a paginated list of knowledge base documents. "
            "Supports filtering by category, publication status, "
            "minimum views, and tag. Also supports searching and ordering."
        ),
    ),
    create=extend_schema(
        summary="Create a document",
        description=(
            "Creates a new knowledge base document. "
            "Authentication is required. The authenticated user "
            "automatically becomes the document author."
        ),
    ),
    retrieve=extend_schema(
        summary="Retrieve a document",
        description="Returns the details of one document identified by its ID.",
    ),
    update=extend_schema(
        summary="Replace a document",
        description="Completely replaces an existing document. Authentication is required.",
    ),
    partial_update=extend_schema(
        summary="Partially update a document",
        description="Updates selected fields of an existing document. Authentication is required.",
    ),
    destroy=extend_schema(
        summary="Delete a document",
        description="Permanently deletes the selected document. Authentication is required.",
    ),
)
class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all().order_by("id")
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_class = DocumentFilter
    search_fields = ["title", "body", "tags__name"]
    ordering_fields = ["title", "created_at", "views"]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


@extend_schema_view(
    list=extend_schema(
        summary="List categories",
        description="Returns all document categories.",
    ),
    create=extend_schema(
        summary="Create a category",
        description="Creates a new category for organizing documents.",
    ),
    retrieve=extend_schema(
        summary="Retrieve a category",
        description="Returns one category identified by its ID.",
    ),
    update=extend_schema(
        summary="Replace a category",
        description="Completely replaces an existing category.",
    ),
    partial_update=extend_schema(
        summary="Partially update a category",
        description="Updates selected fields of an existing category.",
    ),
    destroy=extend_schema(
        summary="Delete a category",
        description="Deletes the selected category.",
    ),
)
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("id")
    serializer_class = CategorySerializer


@extend_schema_view(
    list=extend_schema(
        summary="List tags",
        description="Returns all tags available for documents.",
    ),
    create=extend_schema(
        summary="Create a tag",
        description="Creates a new tag that can be assigned to documents.",
    ),
    retrieve=extend_schema(
        summary="Retrieve a tag",
        description="Returns one tag identified by its ID.",
    ),
    update=extend_schema(
        summary="Replace a tag",
        description="Completely replaces an existing tag.",
    ),
    partial_update=extend_schema(
        summary="Partially update a tag",
        description="Updates selected fields of an existing tag.",
    ),
    destroy=extend_schema(
        summary="Delete a tag",
        description="Deletes the selected tag.",
    ),
)
class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all().order_by("id")
    serializer_class = TagSerializer
