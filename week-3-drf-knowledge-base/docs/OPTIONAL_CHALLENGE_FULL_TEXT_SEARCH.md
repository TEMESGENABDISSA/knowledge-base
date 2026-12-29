# Optional Challenge 3: PostgreSQL Full-Text Search

## 1. Objective

Implement PostgreSQL Full-Text Search in the Django Knowledge Base application.

The feature allows users to search documents using words or phrases and displays results ordered by relevance.

## 2. Technologies Used

- Python
- Django 5.2
- PostgreSQL
- Django PostgreSQL Search API
- HTML and CSS

## 3. Implementation

### SearchVector

`SearchVector` converts document text into searchable data.

Two fields are included:

- `title` with weight `A` (higher importance).
- `body` with weight `B` (lower importance).

This makes title matches more important than body matches.

### SearchQuery

`SearchQuery` converts user input into a PostgreSQL search query.

The implementation uses:

- `search_type="websearch"`
- `config="english"`

This supports normal search phrases and English-language text processing.

### SearchRank

`SearchRank` calculates the relevance score of matching documents.

Results are sorted from highest to lowest relevance using:

`order_by("-rank")`

### SearchHeadline

`SearchHeadline` generates a preview of matching text.

The implementation uses square brackets to identify matching words.

Example:

`This guide explains [Django], Python programming, and database design.`

## 4. Files Created or Updated

| File                                          | Purpose                                 |
| --------------------------------------------- | --------------------------------------- |
| `documents/views.py`                          | Implements the document search view     |
| `config/urls.py`                              | Registers the search URL                |
| `templates/documents/search_results.html`     | Displays the search form and results    |
| `documents/fulltext_search_practice.py`       | Demonstrates and tests full-text search |
| `docs/OPTIONAL_CHALLENGE_FULL_TEXT_SEARCH.md` | Documents the implementation            |

## 5. Search URL

The search page is available at:

`http://127.0.0.1:8000/documents/search/`

Example search:

`http://127.0.0.1:8000/documents/search/?q=Django`

The application displays matching documents, relevance scores, and highlighted previews.

## 6. Testing and Results

A reusable practice script was created to test the search functionality.

The tests created two temporary documents and checked the following:

| Search term       | Expected result     |
| ----------------- | ------------------- |
| Django            | Both test documents |
| Python            | Main test document  |
| database          | Main test document  |
| technical support | Main test document  |

All four searches returned the expected results.

### Relevance Ranking

The search ranking test produced:

| Document                         | Relevance score |
| -------------------------------- | --------------: |
| Django and Python Database Guide |          0.6687 |
| Backend Support Notes            |          0.2432 |

The document containing Django in its title received a higher relevance score than the document containing it only in its body.

### Highlighted Search Results

The application successfully displayed matching words in document previews using square-bracket markers.

### Cleanup

The practice script automatically deleted its two temporary test documents.

Final database verification:

- Total documents: 1,000
- Temporary test documents: 0

## 7. Final Verification

The following commands were executed successfully:

```powershell
python manage.py check
```

Result:

`System check identified no issues (0 silenced).`

```powershell
python manage.py makemigrations --check --dry-run
```

Result:

`No changes detected`

No migration was required because the implementation uses PostgreSQL full-text search expressions without adding or changing model fields.

## 8. Conclusion

PostgreSQL Full-Text Search was successfully implemented in the Django Knowledge Base application.

The application can search document titles and bodies, rank results by relevance, and display highlighted text previews.

The implementation demonstrates how Django integrates with PostgreSQL's built-in full-text search capabilities.
