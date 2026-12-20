\# Optional Challenge 1: PostgreSQL JSONField



\## 1. Overview



This optional challenge extends the Knowledge Base application by adding a JSONField to the Document model.



The purpose is to store flexible metadata without creating additional database columns for every possible document attribute.



\## 2. Implementation



Added the following field to the `Document` model:



```python

metadata = models.JSONField(default=dict, blank=True)

```



\### Field explanation



\- `models.JSONField`: stores structured JSON data.

\- `default=dict`: creates an empty dictionary when no metadata is provided.

\- `blank=True`: allows the field to be empty in forms.



PostgreSQL stores Django JSONField data using JSONB.



\## 3. Example JSON Data



A document can store metadata such as:



```json

{

&#x20;   "difficulty": "beginner",

&#x20;   "reading\_time": 5,

&#x20;   "language": "English"

}

```



Different documents can have different metadata.



\## 4. Database Migration



Created the migration:



`0002\_document\_metadata.py`



Applied it successfully using:



```bash

python manage.py makemigrations documents

python manage.py migrate

```



Migration result:



`Applying documents.0002\_document\_metadata... OK`



\## 5. JSONField Queries



The practice script demonstrates three query techniques.



\### A. Filter by a text value



```python

Document.objects.filter(metadata\_\_difficulty="beginner")

```



\### B. Filter by a numeric value



```python

Document.objects.filter(metadata\_\_reading\_time\_\_lte=5)

```



\### C. Filter by an exact JSON object



```python

Document.objects.filter(

&#x20;   metadata={

&#x20;       "difficulty": "beginner",

&#x20;       "reading\_time": 5,

&#x20;       "language": "English",

&#x20;   }

)

```



\## 6. Testing



Created `documents/jsonfield\_practice.py` to demonstrate JSONField operations.



All tests passed:



| Test | Result |

|---|---|

| Create documents with JSON metadata | Passed |

| Filter by difficulty | Passed |

| Filter by reading time | Passed |

| Search for an exact JSON object | Passed |

| Clean up temporary documents | Passed |



Two temporary documents were created and successfully deleted.



The original database records were preserved:



\- Total documents: 1,000

\- Published documents: 500

\- Unpublished documents: 500

\- Documents with empty metadata: 1,000



\## 7. Files Changed



\- `documents/models.py`

\- `documents/migrations/0002\_document\_metadata.py`

\- `documents/jsonfield\_practice.py`

\- `docs/OPTIONAL\_CHALLENGE\_JSONFIELD.md`



\## 8. What I Learned



Through this challenge, I learned:



1\. How Django JSONField works with PostgreSQL.

2\. How to store flexible JSON metadata.

3\. How to query JSON text values.

4\. How to query numeric values inside JSON data.

5\. How to search for an exact JSON object.

6\. How to use Django migrations to update an existing database.



\## 9. Status



\*\*Completed and tested successfully.\*\*
