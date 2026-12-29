

\# Optional Challenge 4: PostgreSQL GIN Index



\## 1. Overview



This challenge implements a PostgreSQL Generalized Inverted Index (GIN) to improve full-text search in the Knowledge Base application.



The index allows PostgreSQL to efficiently locate documents containing specific search terms in their titles and bodies.



\## 2. Technology Used



\- Python 3.13.5

\- Django 5.2.20

\- PostgreSQL 19

\- Django PostgreSQL extensions

\- PostgreSQL GIN index



\## 3. Implementation



A functional GIN index was added to the Document model using Django's GinIndex and SearchVector.



The index combines two fields:



\- Title: weight A (higher importance).

\- Body: weight B (lower importance).



Both fields use the English full-text search configuration.



Index name:



`document\_search\_gin`



Migration created:



`0004\_document\_document\_search\_gin.py`



\## 4. Database Migration



The following commands were executed:



```powershell

python manage.py makemigrations documents

python manage.py migrate documents

python manage.py showmigrations documents

```



All four document migrations were successfully applied.



\## 5. Query Execution Plan



PostgreSQL statistics were updated using:



```sql

ANALYZE documents\_document;

```



The Django ORM query execution plan was inspected using:



```python

queryset.explain(analyze=True, buffers=True)

```



The execution plan confirmed that PostgreSQL used:



```text

Bitmap Heap Scan on documents\_document

&#x20;   -> Bitmap Index Scan on document\_search\_gin

```



This confirms that PostgreSQL used the newly created GIN index for full-text searching.



\### Measured query plan



| Measurement | Result |

|---|---:|

| Index used | Yes |

| Index searches | 1 |

| Execution time | 0.298 ms |

| Planning time | 5.909 ms |

| Matching documents in this query | 0 |



The initial query returned no matching documents because the existing seeded documents did not contain the search term `django`.



However, the execution plan confirmed that PostgreSQL used the GIN index.



The execution time is a measurement from this particular test, not a general performance benchmark.



\## 6. Full-Text Search Testing



The existing full-text search practice script was executed:



```powershell

python manage.py shell -c "from documents.fulltext\_search\_practice import run\_fulltext\_search\_practice; run\_fulltext\_search\_practice()"

```



All tests passed.



Test results:



| Search term | Matching documents |

|---|---:|

| Django | 2 |

| Python | 1 |

| database | 1 |

| technical support | 1 |



The tests also confirmed:



\- Search ranking by relevance.

\- Higher relevance for title matches.

\- Highlighting matching words.

\- Successful deletion of temporary test documents.



Example relevance scores:



| Document | Relevance |

|---|---:|

| Django and Python Database Guide | 0.6687 |

| Backend Support Notes | 0.2432 |



\## 7. Final Verification



The following checks were completed:



```powershell

python manage.py check

python manage.py makemigrations --check --dry-run

python manage.py showmigrations documents

```



Results:



\- Django system check: passed.

\- Migration consistency check: passed.

\- All four migrations: applied.

\- Full-text search tests: passed.

\- GIN index usage: confirmed.



\## 8. Conclusion



The Knowledge Base application now uses a PostgreSQL GIN index for full-text searching across document titles and bodies.



The implementation demonstrates how Django's PostgreSQL extensions can create functional database indexes and how PostgreSQL execution plans can verify index usage.



GIN indexes require additional storage and maintenance when documents are inserted or updated, so their usefulness should be evaluated against the application's search workload.
