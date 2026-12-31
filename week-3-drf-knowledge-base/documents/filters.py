import django_filters

from .models import Document


# TASK 5: DOCUMENT FILTERING

class DocumentFilter(django_filters.FilterSet):
    category = django_filters.NumberFilter(
        field_name="category_id",
        lookup_expr="exact",
    )

    is_published = django_filters.BooleanFilter(
        field_name="is_published",
    )

    min_views = django_filters.NumberFilter(
        field_name="views",
        lookup_expr="gte",
    )

    tag = django_filters.CharFilter(
        field_name="tags__name",
        lookup_expr="iexact",
        distinct=True,
    )

    class Meta:
        model = Document
        fields = [
            "category",
            "is_published",
        ]
