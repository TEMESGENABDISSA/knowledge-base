

\# Optional Challenge 2: PostgreSQL ArrayField



\## 1. Overview



This challenge demonstrates how to use Django's PostgreSQL-specific

`ArrayField` to store multiple values of the same data type in one

database column.



A `Document` can now store multiple keywords directly in PostgreSQL.



Example:



```python

keywords = \["python", "django", "backend"]

```



\## 2. Model Implementation



The following import was added to `documents/models.py`:



```python

from django.contrib.postgres.fields import ArrayField

```



The following field was added to the `Document` model:



```python

keywords = ArrayField(

&#x20;   models.CharField(max\_length=50),

&#x20;   default=list,

&#x20;   blank=True

)

```



\### Field Explanation



\- `ArrayField`: Stores multiple values in a PostgreSQL array.

\- `CharField(max\_length=50)`: Each keyword is text with a maximum length of 50.

\- `default=list`: New documents receive an empty list by default.

\- `blank=True`: The field can be left empty.



\## 3. Database Migration



Created migration:



`documents/migrations/0003\_document\_keywords.py`



Applied successfully using:



```powershell

python manage.py migrate

```



Result:



```text

Applying documents.0003\_document\_keywords... OK

```



\## 4. ArrayField Query Examples



\### Contains



Find documents containing a specific keyword:



```python

Document.objects.filter(keywords\_\_contains=\["python"])

```



\### Overlap



Find documents containing at least one of the specified keywords:



```python

Document.objects.filter(

&#x20;   keywords\_\_overlap=\["django", "backend"]

)

```



\### Array Length



Find documents containing exactly three keywords:



```python

Document.objects.filter(keywords\_\_len=3)

```



\### Exact Match



Find documents with an exact keyword array:



```python

Document.objects.filter(

&#x20;   keywords\_\_exact=\["python", "programming", "backend"]

)

```



\## 5. Testing Results



Created two temporary documents:



1\. ArrayField Python Tutorial

2\. ArrayField Django Tutorial



Both documents were successfully stored with their keyword arrays.



All five operations were tested successfully:



| Test | Result |

|---|---|

| Create documents with arrays | Passed |

| Filter using `contains` | Passed |

| Filter using `overlap` | Passed |

| Filter using array length | Passed |

| Filter using exact array | Passed |

| Delete temporary documents | Passed |



Both temporary documents were deleted after testing.



The original 1,000 documents were preserved.



\## 6. Files Changed



\- `documents/models.py`

\- `documents/migrations/0003\_document\_keywords.py`

\- `documents/arrayfield\_practice.py`

\- `docs/OPTIONAL\_CHALLENGE\_ARRAYFIELD.md`



\## 7. Lessons Learned



\- PostgreSQL supports array data types.

\- Django provides `ArrayField` through `django.contrib.postgres.fields`.

\- ArrayField stores multiple values of one base data type.

\- Django provides `contains`, `overlap`, `len`, and `exact` lookups.

\- ArrayField is useful when a record needs a simple list of values.



\## 8. Status



\*\*Completed and tested successfully.\*\*
