
# Task 7: Django Query Optimization

## 1. Introduction

The purpose of this task is to understand and solve the N+1 query problem in Django using Django ORM optimization techniques.

The project uses Django and PostgreSQL with a Knowledge Base database containing 1,000 documents.

## 2. The N+1 Query Problem

The N+1 query problem happens when Django executes one query to retrieve a list of objects and then executes additional queries for each related object.

For example, retrieving 10 documents and accessing each document's author can result in:

- 1 query to retrieve documents.
- 10 additional queries to retrieve authors.

Total: 11 database queries.

This creates unnecessary database communication and can reduce application performance.

## 3. select_related()

`select_related()` is used to optimize relationships such as ForeignKey and OneToOneField.

It uses SQL JOINs to retrieve related objects in the same database query.

Example:

```python
documents = Document.objects.select_related("author")[:10]

for document in documents:
    print(document.title, document.author.username)
```

### Result

| Method | Queries |
|---|---:|
| Normal query | 11 |
| Using select_related() | 1 |
| Queries saved | 10 |

Query reduction: 90.91%.

## 4. prefetch_related()

`prefetch_related()` is used to optimize ManyToManyField and reverse relationships.

It retrieves related objects using separate queries and connects them in Python.

Example:

```python
documents = Document.objects.prefetch_related("tags")[:10]

for document in documents:
    tags = document.tags.all()
    print(document.title, [tag.name for tag in tags])
```

### Result

| Method | Queries |
|---|---:|
| Normal query | 11 |
| Using prefetch_related() | 2 |
| Queries saved | 9 |

Query reduction: 81.82%.

## 5. Performance Comparison

The experiments were performed using 10 documents from the Knowledge Base database.

| Relationship | Normal Queries | Optimized Queries | Reduction |
|---|---:|---:|---:|
| Document Authors | 11 | 1 | 90.91% |
| Document Tags | 11 | 2 | 81.82% |

Both optimization techniques significantly reduced the number of database queries.

## 6. Tools and Technologies

- Python
- Django ORM
- PostgreSQL
- select_related()
- prefetch_related()
- CaptureQueriesContext

## 7. Conclusion

This task demonstrated how Django ORM optimization techniques help solve the N+1 query problem.

`select_related()` reduced author-related queries from 11 to 1.

`prefetch_related()` reduced tag-related queries from 11 to 2.

These techniques help reduce unnecessary database queries and improve the efficiency of Django applications.

**Task 7 Status: Completed**
