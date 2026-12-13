
-- =========================================
-- KNOWLEDGE BASE DATABASE
-- ANALYTICAL QUERIES
-- =========================================


-- =========================================
-- QUERY 1: Display documents with their tags
-- Demonstrates: JOIN across three tables
-- =========================================

SELECT
    documents.title,
    tags.name AS tag_name
FROM documents
JOIN document_tags
    ON documents.id = document_tags.document_id
JOIN tags
    ON document_tags.tag_id = tags.id
ORDER BY documents.id, tags.name;


-- =========================================
-- QUERY 2: Display documents with categories
-- Demonstrates: JOIN across two tables
-- =========================================

SELECT
    documents.title,
    categories.name AS category_name
FROM documents
JOIN categories
    ON documents.category_id = categories.id
ORDER BY documents.id;


-- =========================================
-- QUERY 3: Count documents per category
-- Demonstrates: LEFT JOIN, COUNT, GROUP BY
-- =========================================

SELECT
    categories.name AS category_name,
    COUNT(documents.id) AS total_documents
FROM categories
LEFT JOIN documents
    ON categories.id = documents.category_id
GROUP BY categories.id, categories.name
ORDER BY total_documents DESC;

-- =========================================
-- QUERY 4: Find categories with at least 4 documents
-- Demonstrates: GROUP BY and HAVING
-- =========================================

SELECT
    categories.name AS category_name,
    COUNT(documents.id) AS total_documents
FROM categories
LEFT JOIN documents
    ON categories.id = documents.category_id
GROUP BY categories.id, categories.name
HAVING COUNT(documents.id) >= 4
ORDER BY total_documents DESC;


-- =========================================
-- QUERY 5: Find the most-used tags
-- Demonstrates: JOIN, COUNT, GROUP BY
-- =========================================

SELECT
    tags.name AS tag_name,
    COUNT(document_tags.document_id) AS usage_count
FROM tags
LEFT JOIN document_tags
    ON tags.id = document_tags.tag_id
GROUP BY tags.id, tags.name
ORDER BY usage_count DESC, tags.name
LIMIT 10;
