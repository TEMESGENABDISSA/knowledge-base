from django.db import models
from django.conf import settings
from django.contrib.postgres.fields import ArrayField
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.search import SearchVector
from django.db.models.functions import Lower


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("name"),
                name="category_name_ci_unique",
            ),
        ]

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("name"),
                name="tag_name_ci_unique",
            ),
        ]

    def __str__(self):
        return self.name


class Document(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    body = models.TextField()

    # Flexible extra information stored as JSON.
    metadata = models.JSONField(default=dict, blank=True)

    # Multiple text keywords stored in a PostgreSQL array.
    keywords = ArrayField(
        models.CharField(max_length=50),
        default=list,
        blank=True
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="documents"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="documents"
    )

    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name="documents"
    )

    is_published = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(title="") & ~models.Q(body=""),
                name="document_content_not_empty",
            ),
        ]
        indexes = [
            GinIndex(
                SearchVector("title", weight="A", config="english")
                + SearchVector("body", weight="B", config="english"),
                name="document_search_gin",
            ),
        ]

    def __str__(self):
        return self.title