
-- =========================================
-- KNOWLEDGE BASE DATABASE
-- DATABASE SCHEMA
-- =========================================

-- =========================================
-- 1. USERS TABLE
-- =========================================

CREATE TABLE users (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_users_full_name
        CHECK (LENGTH(TRIM(full_name)) > 0),

    CONSTRAINT chk_users_email
        CHECK (
            LENGTH(TRIM(email)) > 0
            AND POSITION('@' IN email) > 1
        )
);

-- =========================================
-- 2. CATEGORIES TABLE
-- =========================================

CREATE TABLE categories (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_categories_name
        CHECK (LENGTH(TRIM(name)) > 0)
);

-- =========================================
-- 3. TAGS TABLE
-- =========================================

CREATE TABLE tags (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_tags_name
        CHECK (LENGTH(TRIM(name)) > 0)
);

-- =========================================
-- 4. DOCUMENTS TABLE
-- =========================================

CREATE TABLE documents (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    user_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_documents_title
        CHECK (LENGTH(TRIM(title)) > 0),

    CONSTRAINT chk_documents_content
        CHECK (LENGTH(TRIM(content)) > 0),

    CONSTRAINT fk_documents_user
        FOREIGN KEY (user_id)
        REFERENCES users(id),

    CONSTRAINT fk_documents_category
        FOREIGN KEY (category_id)
        REFERENCES categories(id)
);

-- =========================================
-- 5. DOCUMENT_TAGS TABLE
-- =========================================

CREATE TABLE document_tags (
    document_id INTEGER NOT NULL,
    tag_id INTEGER NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (document_id, tag_id),

    CONSTRAINT fk_document_tags_document
        FOREIGN KEY (document_id)
        REFERENCES documents(id),

    CONSTRAINT fk_document_tags_tag
        FOREIGN KEY (tag_id)
        REFERENCES tags(id)
);