from django.contrib import admin
from .models import Category, Tag, Document


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "author",
        "category",
        "is_published",
        "views",
        "created_at",
    )

    list_filter = ("is_published", "category", "created_at")

    search_fields = ("title", "body", "author__username")

    ordering = ("-created_at",)

    filter_horizontal = ("tags",)