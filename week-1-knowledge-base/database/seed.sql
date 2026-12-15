
-- =========================================
-- 1. INSERT USERS
-- =========================================

INSERT INTO users (full_name, email)
VALUES
    ('Abebe Kebede', 'abebe@example.com'),
    ('Mekdes Alemu', 'mekdes@example.com'),
    ('Dawit Tadesse', 'dawit@example.com'),
    ('Hana Tesfaye', 'hana@example.com'),
    ('Samuel Bekele', 'samuel@example.com');



-- =========================================
-- 2. INSERT CATEGORIES
-- =========================================

INSERT INTO categories (name, description)
VALUES
    ('Technical Support', 'Help with technical issues and system errors.'),
    ('Account Management', 'Instructions for managing user accounts.'),
    ('Installation Guides', 'Step-by-step software installation instructions.'),
    ('Troubleshooting', 'Solutions to common technical problems.'),
    ('Security', 'Security, privacy, and account protection guidance.');


-- =========================================
-- 3. INSERT TAGS
-- =========================================

INSERT INTO tags (name)
VALUES
    ('password'),
    ('security'),
    ('account'),
    ('installation'),
    ('software'),
    ('network'),
    ('troubleshooting'),
    ('database'),
    ('backup'),
    ('performance');
-- =========================================
-- 4. INSERT DOCUMENTS
-- =========================================

INSERT INTO documents (title, content, user_id, category_id)
VALUES
    ('How to Reset a Password',
     'Follow the password reset process to regain access to your account.',
     1, 2),

    ('Fixing Network Connection Issues',
     'Check network cables, Wi-Fi settings, and network configuration.',
     2, 1),

    ('Installing Python on Windows',
     'Download Python, run the installer, and configure the PATH variable.',
     3, 3),

    ('How to Create a User Account',
     'Learn how to register and create a new user account.',
     4, 2),

    ('Basic Database Backup Guide',
     'Learn the basic steps for creating and storing database backups.',
     5, 5),

    ('Protecting Your Account',
     'Use strong passwords and security practices to protect your account.',
     1, 5),

    ('Troubleshooting Slow Computer Performance',
     'Identify common causes of slow computer performance and resolve them.',
     2, 4),

    ('Installing PostgreSQL',
     'Download and install PostgreSQL on your computer.',
     3, 3),

    ('Recovering a Forgotten Username',
     'Follow the account recovery process to find a forgotten username.',
     4, 2),

    ('Understanding Database Backups',
     'Understand why database backups are important and how they work.',
     5, 5),

    ('How to Update Software',
     'Learn how to check for and install software updates.',
     1, 3),

    ('Resolving Login Problems',
     'Troubleshoot common problems that prevent users from logging in.',
     2, 4),

    ('Connecting to a PostgreSQL Database',
     'Learn how to establish a connection to a PostgreSQL database.',
     3, 1),

    ('Keeping Personal Information Secure',
     'Follow recommended practices for protecting personal information.',
     4, 5),

    ('Creating a Database Table',
     'Learn how to create a database table using SQL.',
     5, 1),

    ('Improving Application Security',
     'Apply security practices to reduce vulnerabilities in applications.',
     1, 5),

    ('Fixing Common Software Errors',
     'Identify and resolve common software errors.',
     2, 4),

    ('Installing Database Drivers',
     'Learn how to install the drivers required for database connections.',
     3, 3),

    ('Managing User Permissions',
     'Understand how to manage user permissions and access rights.',
     4, 2),

    ('Monitoring Database Performance',
     'Learn basic techniques for monitoring database performance.',
     5, 1);

-- =========================================
-- 5. INSERT DOCUMENT-TAG RELATIONSHIPS
-- =========================================

INSERT INTO document_tags (document_id, tag_id)
VALUES
    (1, 1), (1, 2), (1, 3),
    (2, 6), (2, 7),
    (3, 4), (3, 5),
    (4, 2), (4, 3),
    (5, 8), (5, 9),
    (6, 2), (6, 3), (6, 1),
    (7, 7), (7, 10),
    (8, 4), (8, 8),
    (9, 3), (9, 1),
    (10, 8), (10, 9),
    (11, 4), (11, 5),
    (12, 7), (12, 3),
    (13, 8), (13, 6),
    (14, 2), (14, 1),
    (15, 8), (15, 10),
    (16, 2), (16, 5),
    (17, 7), (17, 5),
    (18, 4), (18, 8),
    (19, 2), (19, 3),
    (20, 10), (20, 8);
