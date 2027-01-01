from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient

from .models import Category, Tag, Document


# TASK 9: API TESTING


class DocumentCRUDTests(APITestCase):

    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )

        self.client.force_authenticate(user=self.user)

        self.category = Category.objects.create(
            name="Testing Category"
        )

        self.tag = Tag.objects.create(
            name="testing"
        )

        self.document = Document.objects.create(
            title="Existing Test Document",
            slug="existing-test-document",
            body="This is an existing document for API testing.",
            author=self.user,
            category=self.category,
            is_published=True,
            views=50,
        )

        self.document.tags.add(self.tag)

    def test_list_documents(self):
        response = self.client.get(reverse("document-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_create_document(self):
        data = {
            "title": "New Test Document",
            "slug": "new-test-document",
            "body": "This document was created through the API.",
            "category": self.category.id,
            "tags": [self.tag.id],
            "is_published": True,
            "metadata": {},
            "keywords": ["testing"],
        }

        response = self.client.post(
            reverse("document-list"),
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        created_document = Document.objects.get(
            slug="new-test-document"
        )

        self.assertEqual(created_document.author, self.user)

    def test_retrieve_document(self):
        response = self.client.get(
            reverse("document-detail", args=[self.document.id])
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Existing Test Document")

    def test_partial_update_document(self):
        response = self.client.patch(
            reverse("document-detail", args=[self.document.id]),
            {"title": "Updated Test Document"},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.document.refresh_from_db()
        self.assertEqual(self.document.title, "Updated Test Document")

    def test_delete_document(self):
        response = self.client.delete(
            reverse("document-detail", args=[self.document.id])
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        self.assertFalse(
            Document.objects.filter(id=self.document.id).exists()
        )

    def test_replace_document(self):
        data = {
            "title": "Replaced Test Document",
            "slug": "existing-test-document",
            "body": "The complete document has been replaced.",
            "category": self.category.id,
            "tags": [self.tag.id],
            "is_published": True,
            "metadata": {},
            "keywords": ["updated"],
        }

        response = self.client.put(
            reverse("document-detail", args=[self.document.id]),
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.document.refresh_from_db()
        self.assertEqual(self.document.title, "Replaced Test Document")

    def test_anonymous_user_can_read_documents(self):
        anonymous_client = APIClient()

        response = anonymous_client.get(reverse("document-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_anonymous_user_cannot_create_documents(self):
        anonymous_client = APIClient()

        data = {
            "title": "Anonymous Test Document",
            "slug": "anonymous-test-document",
            "body": "An anonymous user should not create this document.",
        }

        response = anonymous_client.post(
            reverse("document-list"),
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

class CategoryAndTagCRUDTests(APITestCase):

    def test_category_crud(self):
        category_data = {
            "name": "API Testing Category",
            "description": "Category created during API testing.",
        }

        create_response = self.client.post(
            reverse("category-list"),
            category_data,
            format="json"
        )

        self.assertEqual(
            create_response.status_code,
            status.HTTP_201_CREATED
        )

        category_id = create_response.data["id"]

        retrieve_response = self.client.get(
            reverse("category-detail", args=[category_id])
        )

        self.assertEqual(
            retrieve_response.status_code,
            status.HTTP_200_OK
        )

        update_response = self.client.put(
            reverse("category-detail", args=[category_id]),
            {
                "name": "Updated API Testing Category",
                "description": "Updated category description.",
            },
            format="json"
        )

        self.assertEqual(
            update_response.status_code,
            status.HTTP_200_OK
        )

        partial_response = self.client.patch(
            reverse("category-detail", args=[category_id]),
            {"name": "Partially Updated Category"},
            format="json"
        )

        self.assertEqual(
            partial_response.status_code,
            status.HTTP_200_OK
        )

        delete_response = self.client.delete(
            reverse("category-detail", args=[category_id])
        )

        self.assertEqual(
            delete_response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Category.objects.filter(id=category_id).exists()
        )

    def test_tag_crud(self):
        create_response = self.client.post(
            reverse("tag-list"),
            {"name": "api-testing"},
            format="json"
        )

        self.assertEqual(
            create_response.status_code,
            status.HTTP_201_CREATED
        )

        tag_id = create_response.data["id"]

        retrieve_response = self.client.get(
            reverse("tag-detail", args=[tag_id])
        )

        self.assertEqual(
            retrieve_response.status_code,
            status.HTTP_200_OK
        )

        update_response = self.client.put(
            reverse("tag-detail", args=[tag_id]),
            {"name": "updated-api-testing"},
            format="json"
        )

        self.assertEqual(
            update_response.status_code,
            status.HTTP_200_OK
        )

        partial_response = self.client.patch(
            reverse("tag-detail", args=[tag_id]),
            {"name": "partially-updated-tag"},
            format="json"
        )

        self.assertEqual(
            partial_response.status_code,
            status.HTTP_200_OK
        )

        delete_response = self.client.delete(
            reverse("tag-detail", args=[tag_id])
        )

        self.assertEqual(
            delete_response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Tag.objects.filter(id=tag_id).exists()
        )

class DocumentValidationTests(APITestCase):

    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            username="validationuser",
            password="TestPassword123!"
        )

        self.client.force_authenticate(user=self.user)

        self.category = Category.objects.create(
            name="Validation Category"
        )

        self.tag = Tag.objects.create(
            name="validation"
        )

        self.valid_data = {
            "title": "Valid Test Document",
            "slug": "valid-test-document",
            "body": "This is a valid document body.",
            "category": self.category.id,
            "tags": [self.tag.id],
            "is_published": False,
            "metadata": {},
            "keywords": [],
        }

    def test_reject_short_title(self):
        data = self.valid_data.copy()
        data["title"] = "Test"

        response = self.client.post(
            reverse("document-list"),
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertFalse(
            Document.objects.filter(slug="valid-test-document").exists()
        )

    def test_reject_published_document_without_body(self):
        data = self.valid_data.copy()
        data["body"] = ""
        data["is_published"] = True

        response = self.client.post(
            reverse("document-list"),
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertFalse(
            Document.objects.filter(slug="valid-test-document").exists()
        )

    def test_reject_nonexistent_category(self):
        data = self.valid_data.copy()
        data["category"] = 999999

        response = self.client.post(
            reverse("document-list"),
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertFalse(
            Document.objects.filter(slug="valid-test-document").exists()
        )

    def test_reject_nonexistent_tag(self):
        data = self.valid_data.copy()
        data["tags"] = [999999]

        response = self.client.post(
            reverse("document-list"),
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertFalse(
            Document.objects.filter(slug="valid-test-document").exists()
        )

class DocumentFilterSearchOrderingTests(APITestCase):

    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            username="filteruser",
            password="TestPassword123!"
        )

        self.client.force_authenticate(user=self.user)

        self.category = Category.objects.create(
            name="Filter Testing Category"
        )

        self.tag = Tag.objects.create(
            name="python"
        )

        self.document_one = Document.objects.create(
            title="Alpha Django Document",
            slug="alpha-django-document",
            body="This document discusses Django and Python.",
            author=self.user,
            category=self.category,
            is_published=True,
            views=100,
        )

        self.document_one.tags.add(self.tag)

        self.document_two = Document.objects.create(
            title="Beta Python Document",
            slug="beta-python-document",
            body="This document discusses Python programming.",
            author=self.user,
            category=self.category,
            is_published=False,
            views=50,
        )

        self.document_three = Document.objects.create(
            title="Gamma Database Document",
            slug="gamma-database-document",
            body="This document discusses database systems.",
            author=self.user,
            is_published=True,
            views=200,
        )

    def test_filter_by_category(self):
        response = self.client.get(
            reverse("document-list"),
            {"category": self.category.id}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 2)

    def test_filter_by_publication_status(self):
        response = self.client.get(
            reverse("document-list"),
            {"is_published": "true"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 2)

    def test_filter_by_minimum_views(self):
        response = self.client.get(
            reverse("document-list"),
            {"min_views": 100}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 2)

    def test_filter_by_tag(self):
        response = self.client.get(
            reverse("document-list"),
            {"tag": "python"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_search_documents(self):
        response = self.client.get(
            reverse("document-list"),
            {"search": "Django"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_search_documents_by_tag(self):
        response = self.client.get(
            reverse("document-list"),
            {"search": "python"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 2)

    def test_order_documents_by_title(self):
        response = self.client.get(
            reverse("document-list"),
            {"ordering": "title"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        titles = [
            document["title"]
            for document in response.data["results"]
        ]

        self.assertEqual(titles, sorted(titles))

    def test_order_documents_by_views_descending(self):
        response = self.client.get(
            reverse("document-list"),
            {"ordering": "-views"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        views = [
            document["views"]
            for document in response.data["results"]
        ]

        self.assertEqual(views, sorted(views, reverse=True))

class DocumentPaginationTests(APITestCase):

    def setUp(self):
        User = get_user_model()

        self.user = User.objects.create_user(
            username="paginationuser",
            password="TestPassword123!"
        )

        documents = [
            Document(
                title=f"Pagination Test Document {number}",
                slug=f"pagination-test-document-{number}",
                body="This document is used to test API pagination.",
                author=self.user,
            )
            for number in range(1, 106)
        ]

        Document.objects.bulk_create(documents)

    def test_default_page_size_is_ten(self):
        response = self.client.get(reverse("document-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 105)
        self.assertEqual(len(response.data["results"]), 10)

    def test_second_page_returns_ten_documents(self):
        response = self.client.get(
            reverse("document-list"),
            {"page": 2}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 10)
        self.assertIsNotNone(response.data["next"])
        self.assertIsNotNone(response.data["previous"])

    def test_custom_page_size_returns_twenty_documents(self):
        response = self.client.get(
            reverse("document-list"),
            {"page": 1, "page_size": 20}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 20)

    def test_maximum_page_size_is_one_hundred(self):
        response = self.client.get(
            reverse("document-list"),
            {"page": 1, "page_size": 500}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 100)

    def test_invalid_page_returns_404(self):
        response = self.client.get(
            reverse("document-list"),
            {"page": 99999}
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

class MissingDocumentTests(APITestCase):

    def test_nonexistent_document_returns_404(self):
        response = self.client.get(
            reverse("document-detail", args=[999999])
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

class APIDocumentationTests(APITestCase):

    def test_openapi_schema_endpoint(self):
        response = self.client.get(reverse("schema"))

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_swagger_documentation_endpoint(self):
        response = self.client.get(reverse("swagger-ui"))

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
