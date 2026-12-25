
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 13: CREATE DATABASE VIEWS
-- =====================================================


-- -----------------------------------------------------
-- VIEW 1: RECEPTIONIST_VIEW
-- -----------------------------------------------------

-- This view provides receptionists with guest
-- and reservation information.
--
-- It combines GUESTS and RESERVATIONS tables.

CREATE OR REPLACE VIEW RECEPTIONIST_VIEW AS

SELECT
    R.RESERVATION_ID,
    G.GUEST_ID,
    G.FIRST_NAME,
    G.LAST_NAME,
    G.EMAIL,
    G.PHONE,
    G.CITY,
    R.BOOKING_DATE,
    R.CHECK_IN_DATE,
    R.CHECK_OUT_DATE,
    R.NUMBER_OF_GUESTS,
    R.RESERVATION_STATUS

FROM RESERVATIONS R

INNER JOIN GUESTS G
    ON R.GUEST_ID = G.GUEST_ID;


-- -----------------------------------------------------
-- VIEW 2: MANAGER_VIEW
-- -----------------------------------------------------

-- This view provides managers with a summary
-- of hotel room inventory and reservation activity.
--
-- It combines ROOM_TYPES, ROOMS and
-- RESERVATION_ROOMS tables.

CREATE OR REPLACE VIEW MANAGER_VIEW AS

SELECT
    RT.ROOM_TYPE_ID,
    RT.TYPE_NAME,
    RT.BASE_PRICE,

    COUNT(DISTINCT RM.ROOM_ID) AS TOTAL_ROOMS,

    COUNT(DISTINCT RR.RESERVATION_ID)
        AS TOTAL_RESERVATIONS,

    COUNT(DISTINCT RR.ROOM_ID)
        AS ASSIGNED_ROOMS

FROM ROOM_TYPES RT

LEFT JOIN ROOMS RM
    ON RT.ROOM_TYPE_ID = RM.ROOM_TYPE_ID

LEFT JOIN RESERVATION_ROOMS RR
    ON RM.ROOM_ID = RR.ROOM_ID

GROUP BY
    RT.ROOM_TYPE_ID,
    RT.TYPE_NAME,
    RT.BASE_PRICE;


-- -----------------------------------------------------
-- VERIFY BOTH VIEWS
-- -----------------------------------------------------

-- 1. Display receptionist view.

SELECT *
FROM RECEPTIONIST_VIEW;


-- 2. Display manager view.

SELECT *
FROM MANAGER_VIEW;


-- 3. Count records in receptionist view.

SELECT COUNT(*) AS TOTAL_RECEPTION_RECORDS
FROM RECEPTIONIST_VIEW;


-- 4. Count room categories in manager view.

SELECT COUNT(*) AS TOTAL_ROOM_CATEGORIES
FROM MANAGER_VIEW;


-- =====================================================
-- END OF VIEW CREATION
-- =====================================================
