
from django.db import connection
from django.test.utils import CaptureQueriesContext

from documents.models import Document


# ==========================================
# TASK 7: DJANGO QUERY OPTIMIZATION
# ==========================================


# 1. NORMAL QUERY (WITHOUT OPTIMIZATION)

print("\n1. NORMAL QUERY - AUTHORS")

with CaptureQueriesContext(connection) as normal_queries:

    documents = Document.objects.all()[:10]

    for document in documents:
        print(document.title, "-", document.author.username)

print("Normal Author Query Count:", len(normal_queries))


# 2. OPTIMIZED QUERY (USING select_related)

print("\n2. OPTIMIZED QUERY - AUTHORS")

with CaptureQueriesContext(connection) as optimized_queries:

    documents = Document.objects.select_related(
        "author"
    )[:10]

    for document in documents:
        print(document.title, "-", document.author.username)

print("Optimized Author Query Count:", len(optimized_queries))


# 3. NORMAL QUERY (WITHOUT prefetch_related)

print("\n3. NORMAL QUERY - TAGS")

with CaptureQueriesContext(connection) as normal_tag_queries:

    documents = Document.objects.all()[:10]

    for document in documents:
        tags = document.tags.all()

        print(
            document.title,
            "-",
            [tag.name for tag in tags]
        )

print("Normal Tag Query Count:", len(normal_tag_queries))


# 4. OPTIMIZED QUERY (USING prefetch_related)

print("\n4. OPTIMIZED QUERY (USING prefetch_related) - TAGS")

with CaptureQueriesContext(connection) as optimized_tag_queries:

    documents = Document.objects.prefetch_related(
        "tags"
    )[:10]

    for document in documents:
        tags = document.tags.all()

        print(
            document.title,
            "-",
            [tag.name for tag in tags]
        )

print("Optimized Tag Query Count:", len(optimized_tag_queries))


# 5. QUERY COMPARISON FUNCTION

def compare_queries(normal_count, optimized_count):

    saved_queries = normal_count - optimized_count

    if normal_count > 0:
        percentage_saved = (
            saved_queries / normal_count
        ) * 100
    else:
        percentage_saved = 0

    print("Normal Queries:", normal_count)
    print("Optimized Queries:", optimized_count)
    print("Queries Saved:", saved_queries)
    print("Percentage Saved:", round(percentage_saved, 2), "%")


# 6. COMPARE AUTHOR QUERIES

print("\n6. AUTHOR QUERY PERFORMANCE")

compare_queries(
    len(normal_queries),
    len(optimized_queries)
)


# 7. COMPARE TAG QUERIES

print("\n7. TAG QUERY PERFORMANCE")

compare_queries(
    len(normal_tag_queries),
    len(optimized_tag_queries)
)
