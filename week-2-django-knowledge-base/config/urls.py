
from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from documents.views import (
    document_list,
    optimized_document_list,
    document_search,
)


urlpatterns = [
    path("admin/", admin.site.urls),

    # Original page (not optimized)
    path("documents/", document_list, name="document_list"),

    # Optimized page
    path(
        "documents/optimized/",
        optimized_document_list,
        name="optimized_document_list"
    ),

    # PostgreSQL full-text search page
    path(
        "documents/search/",
        document_search,
        name="document_search"
    ),
]

if settings.DEBUG:
    import debug_toolbar

    urlpatterns += [
        path("__debug__/", include(debug_toolbar.urls)),
    ]
