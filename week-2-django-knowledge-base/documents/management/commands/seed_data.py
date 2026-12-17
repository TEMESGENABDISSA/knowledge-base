
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction

from documents.models import Category, Tag, Document


class Command(BaseCommand):
    help = "Create sample categories, tags, authors, and documents"

    @transaction.atomic
    def handle(self, *args, **options):

        User = get_user_model()

        # 1. Create at least 5 categories
        category_names = [
            "Technical Support",
            "Account Management",
            "Installation Guides",
            "Troubleshooting",
            "Security",
        ]

        categories = []

        for name in category_names:
            category, created = Category.objects.get_or_create(
                name=name,
                defaults={"description": f"Articles about {name}"}
            )
            categories.append(category)

        self.stdout.write(self.style.SUCCESS(
            "Categories created or verified."
        ))

        # 2. Create at least 10 tags
        tag_names = [
            "python",
            "django",
            "database",
            "security",
            "installation",
            "network",
            "backup",
            "performance",
            "authentication",
            "troubleshooting",
        ]

        tags = []

        for name in tag_names:
            tag, created = Tag.objects.get_or_create(name=name)
            tags.append(tag)

        self.stdout.write(self.style.SUCCESS(
            "Tags created or verified."
        ))

        # 3. Ensure at least 5 authors exist
        author_number = 1

        while User.objects.count() < 5:
            username = f"seed_author_{author_number}"

            if not User.objects.filter(username=username).exists():
                User.objects.create_user(
                    username=username,
                    email=f"{username}@example.com",
                    first_name=f"Author{author_number}",
                    last_name="Sample",
                    password=None,
                )

            author_number += 1

        authors = list(User.objects.order_by("id")[:5])

        self.stdout.write(self.style.SUCCESS(
            "At least 5 authors are available."
        ))

        # 4. Create documents until there are at least 1000
        existing_count = Document.objects.count()
        remaining = max(0, 1000 - existing_count)

        documents = []
        number = 1

        while len(documents) < remaining:
            slug = f"seed-document-{number:04d}"

            if not Document.objects.filter(slug=slug).exists():
                index = len(documents)

                documents.append(
                    Document(
                        title=f"Sample Knowledge Base Document {number}",
                        slug=slug,
                        body=(
                            f"This is sample document {number}. "
                            "It contains information for the "
                            "Knowledge Base project."
                        ),
                        author=authors[index % len(authors)],
                        category=categories[index % len(categories)],
                        is_published=(index % 2 == 0),
                        views=index * 10,
                    )
                )

            number += 1

        created_documents = Document.objects.bulk_create(
            documents,
            batch_size=500
        )

        # 5. Connect documents with tags
        through_model = Document.tags.through
        tag_relationships = []

        for index, document in enumerate(created_documents):
            first_tag = tags[index % len(tags)]
            second_tag = tags[(index + 1) % len(tags)]

            tag_relationships.append(
                through_model(
                    document_id=document.id,
                    tag_id=first_tag.id,
                )
            )

            tag_relationships.append(
                through_model(
                    document_id=document.id,
                    tag_id=second_tag.id,
                )
            )

        through_model.objects.bulk_create(
            tag_relationships,
            batch_size=1000,
            ignore_conflicts=True,
        )

        # 6. Display final results
        self.stdout.write("")
        self.stdout.write(self.style.SUCCESS(
            "DATABASE SEEDING COMPLETED!"
        ))

        self.stdout.write(f"Users: {User.objects.count()}")
        self.stdout.write(f"Categories: {Category.objects.count()}")
        self.stdout.write(f"Tags: {Tag.objects.count()}")
        self.stdout.write(f"Documents: {Document.objects.count()}")
