
from documents.models import Category, Tag, Document
from django.db import transaction
from django.db.models import Q, F, Count, Avg, Sum


# ==========================================
# TASK 6: DJANGO ORM PRACTICE
# ==========================================


# 1. Retrieve all documents
all_documents = Document.objects.all()

print("\n1. ALL DOCUMENTS")
print("Total Documents:", all_documents.count())


# 2. Retrieve published documents
published_documents = Document.objects.filter(is_published=True)

print("\n2. PUBLISHED DOCUMENTS")
print("Published Documents:", published_documents.count())


# 3. Retrieve unpublished documents
unpublished_documents = Document.objects.filter(is_published=False)

print("\n3. UNPUBLISHED DOCUMENTS")
print("Unpublished Documents:", unpublished_documents.count())


# 4. Search documents by title
search_results = Document.objects.filter(
    title__icontains="knowledge"
)

print("\n4. SEARCH DOCUMENT TITLES")
print("Matching Documents:", search_results.count())

for document in search_results[:5]:
    print(document.title)


# 5. Retrieve the latest 10 documents
latest_documents = Document.objects.order_by("-created_at")[:10]

print("\n5. LATEST 10 DOCUMENTS")

for document in latest_documents:
    print(document.title, document.created_at)


# 6. Find documents with more than 100 views
popular_documents = Document.objects.filter(views__gt=100)

print("\n6. DOCUMENTS WITH MORE THAN 100 VIEWS")
print("Popular Documents:", popular_documents.count())

for document in popular_documents[:5]:
    print(document.title, "Views:", document.views)


# 7. Retrieve documents by category
security_documents = Document.objects.filter(
    category__name="Security"
)

print("\n7. DOCUMENTS IN SECURITY CATEGORY")
print("Security Documents:", security_documents.count())

for document in security_documents[:5]:
    print(document.title)


# 8. Find documents with zero views
zero_view_documents = Document.objects.filter(views=0)

print("\n8. DOCUMENTS WITH ZERO VIEWS")
print("Zero View Documents:", zero_view_documents.count())

for document in zero_view_documents[:5]:
    print(document.title, "Views:", document.views)


# 9. Count published documents
published_count = Document.objects.filter(is_published=True).count()

print("\n9. COUNT PUBLISHED DOCUMENTS")
print("Total Published Documents:", published_count)


# 10. Count documents in each category
category_counts = Category.objects.annotate(
    document_count=Count("documents")
)

print("\n10. DOCUMENT COUNT BY CATEGORY")

for category in category_counts:
    print(category.name, ":", category.document_count)


# 11. Search using Q object (OR condition)
q_search_results = Document.objects.filter(
    Q(title__icontains="knowledge") |
    Q(body__icontains="sample")
)

print("\n11. SEARCH USING Q OBJECT")
print("Matching Documents:", q_search_results.count())

for document in q_search_results[:5]:
    print(document.title)


# 12. Update document views using F expression
print("\n12. UPDATE VIEWS USING F EXPRESSION")

with transaction.atomic():
    sample_document = Document.objects.order_by("id").first()

    original_views = sample_document.views

    Document.objects.filter(id=sample_document.id).update(
        views=F("views") + 1
    )

    sample_document.refresh_from_db()

    print("Document:", sample_document.title)
    print("Original Views:", original_views)
    print("Views After F Expression:", sample_document.views)

    transaction.set_rollback(True)


# 13. Calculate total and average views using aggregate
view_statistics = Document.objects.aggregate(
    total_views=Sum("views"),
    average_views=Avg("views")
)

print("\n13. AGGREGATE VIEW STATISTICS")
print("Total Views:", view_statistics["total_views"])
print("Average Views:", view_statistics["average_views"])


# 14. Find categories with more than 5 documents
categories_with_many_documents = Category.objects.annotate(
    document_count=Count("documents")
).filter(
    document_count__gt=5
)

print("\n14. CATEGORIES WITH MORE THAN 5 DOCUMENTS")
print("Matching Categories:", categories_with_many_documents.count())

for category in categories_with_many_documents:
    print(category.name, ":", category.document_count, "documents")
