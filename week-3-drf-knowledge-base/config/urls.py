
from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

from documents.views import (
    document_list,
    optimized_document_list,
    document_search,
)


urlpatterns = [
    # Django admin
    path("admin/", admin.site.urls),

    # Existing Week 2 pages
    path("documents/", document_list, name="document_list"),

    path(
        "documents/optimized/",
        optimized_document_list,
        name="optimized_document_list",
    ),

    path(
        "documents/search/",
        document_search,
        name="document_search",
    ),

    # API documentation
    path(
        "api/schema/",
        SpectacularAPIView.as_view(),
        name="schema",
    ),

    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]


if settings.DEBUG:
    import debug_toolbar

    urlpatterns += [
        path("__debug__/", include(debug_toolbar.urls)),
    ]
