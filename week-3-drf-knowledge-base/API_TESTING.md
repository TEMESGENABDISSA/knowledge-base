# API Testing Guide

## Base URL

http://127.0.0.1:8000/

## API Documentation

- Swagger UI: http://127.0.0.1:8000/api/docs/
- OpenAPI Schema: http://127.0.0.1:8000/api/schema/

## Filtering

- GET /api/documents/?category=1
- GET /api/documents/?is_published=true
- GET /api/documents/?min_views=100
- GET /api/documents/?tag=python

## Searching

- GET /api/documents/?search=django

## Ordering

- GET /api/documents/?ordering=title
- GET /api/documents/?ordering=-views

## Pagination

- GET /api/documents/?page=2
- GET /api/documents/?page=1&page_size=20

## CRUD Operations

- GET /api/documents/ - List documents
- POST /api/documents/ - Create a document
- GET /api/documents/1/ - Retrieve a document
- PUT /api/documents/1/ - Replace a document
- PATCH /api/documents/1/ - Partially update a document
- DELETE /api/documents/1/ - Delete a document

Category and tag endpoints are available under /api/categories/ and /api/tags/.

## Expected HTTP Status Codes

- 200 - Successful request
- 201 - Resource created
- 204 - Resource deleted successfully
- 400 - Invalid request data
- 403 - Permission denied
- 404 - Resource not found

## Automated Testing

Run the complete API test suite:

.\.venv\Scripts\python.exe manage.py test documents

The test suite covers CRUD operations, validation, filtering, searching, ordering, pagination, missing documents, and API documentation.
