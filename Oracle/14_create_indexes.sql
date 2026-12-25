
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 14: CREATE DATABASE INDEXES
-- =====================================================


-- -----------------------------------------------------
-- INDEX 1: GUEST CITY
-- -----------------------------------------------------

-- Helps search guests based on their city.

CREATE INDEX IDX_GUEST_CITY
ON GUESTS(CITY);


-- -----------------------------------------------------
-- INDEX 2: RESERVATION CHECK-IN DATE
-- -----------------------------------------------------

-- Helps retrieve reservations based on check-in dates.

CREATE INDEX IDX_RES_CHECKIN
ON RESERVATIONS(CHECK_IN_DATE);


-- -----------------------------------------------------
-- INDEX 3: ROOM TYPE
-- -----------------------------------------------------

-- Helps find rooms belonging to a particular
-- room category.

CREATE INDEX IDX_ROOM_TYPE
ON ROOMS(ROOM_TYPE_ID);


-- -----------------------------------------------------
-- VERIFY CREATED INDEXES
-- -----------------------------------------------------

SELECT
    INDEX_NAME,
    TABLE_NAME,
    UNIQUENESS,
    STATUS
FROM USER_INDEXES
WHERE INDEX_NAME IN (
    'IDX_GUEST_CITY',
    'IDX_RES_CHECKIN',
    'IDX_ROOM_TYPE'
)
ORDER BY INDEX_NAME;


-- -----------------------------------------------------
-- DISPLAY INDEXED COLUMNS
-- -----------------------------------------------------

SELECT
    INDEX_NAME,
    TABLE_NAME,
    COLUMN_NAME
FROM USER_IND_COLUMNS
WHERE INDEX_NAME IN (
    'IDX_GUEST_CITY',
    'IDX_RES_CHECKIN',
    'IDX_ROOM_TYPE'
)
ORDER BY INDEX_NAME;


-- =====================================================
-- END OF INDEX CREATION
-- =====================================================



SELECT NAME, OPEN_MODE
FROM V$PDBS;

ALTER SESSION SET CONTAINER = FREEPDB1;

SHOW CON_NAME;

SELECT TABLE_NAME
FROM USER_TABLES
ORDER BY TABLE_NAME;