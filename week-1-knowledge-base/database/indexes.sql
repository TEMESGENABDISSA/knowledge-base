
-- =========================================
-- KNOWLEDGE BASE DATABASE
-- INDEXING AND PERFORMANCE ANALYSIS
-- =========================================


-- =========================================
-- 1. BASELINE QUERY (BEFORE INDEXING)
-- =========================================

-- Find all documents created by user ID 3.
-- Before creating the index, PostgreSQL used
-- a Sequential Scan.

EXPLAIN ANALYZE
SELECT *
FROM documents
WHERE user_id = 3;


-- =========================================
-- 2. CREATE INDEX
-- =========================================

-- This index helps PostgreSQL locate documents
-- by user_id when the query planner chooses to use it.

CREATE INDEX IF NOT EXISTS idx_documents_user_id
ON documents(user_id);


-- =========================================
-- 3. TEST QUERY (AFTER INDEXING)
-- =========================================

EXPLAIN ANALYZE
SELECT *
FROM documents
WHERE user_id = 3;


-- =========================================
-- 4. PERFORMANCE ANALYSIS
-- =========================================

-- BEFORE INDEXING:
-- Scan Type: Sequential Scan
-- Execution Time: 0.036 ms
-- Matching Rows: 4
--
-- AFTER INDEXING:
-- Scan Type: Sequential Scan
-- Execution Time: 0.052 ms
-- Matching Rows: 4
--
-- OBSERVATION:
-- PostgreSQL continued using Sequential Scan
-- because the documents table contains only
-- 20 rows. Scanning a small table can be cheaper
-- than accessing an index.
--
-- CONCLUSION:
-- The index was successfully created, but it
-- did not improve the measured execution time
-- for this small dataset. On a larger dataset,
-- the index may help queries filtering by user_id.
