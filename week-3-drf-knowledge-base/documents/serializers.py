
from rest_framework import serializers

from .models import Category, Tag, Document


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "description",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
        ]


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = [
            "id",
            "name",
        ]
        read_only_fields = [
            "id",
        ]


# TASK 2
class DocumentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)

    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        allow_null=True,
        required=False,
    )

    tags = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        required=False,
    )

    class Meta:
        model = Document
        fields = [
            "id",
            "title",
            "slug",
            "body",
            "metadata",
            "keywords",
            "author",
            "category",
            "tags",
            "is_published",
            "views",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "author",
            "views",
            "created_at",
            "updated_at",
        ]

    # TASK 3: SERIALIZER VALIDATION
    def validate_title(self, value):
        title = value.strip()

        if len(title) < 5:
            raise serializers.ValidationError(
                "Title must contain at least 5 characters."
            )

        return title

    def validate(self, attrs):
        body = attrs.get(
            "body",
            self.instance.body if self.instance else ""
        )

        is_published = attrs.get(
            "is_published",
            self.instance.is_published if self.instance else False
        )

        if is_published and not body.strip():
            raise serializers.ValidationError({
                "body": "Body is required when publishing a document."
            })

        return attrs
