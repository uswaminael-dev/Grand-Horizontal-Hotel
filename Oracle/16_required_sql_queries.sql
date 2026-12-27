<<<<<<< HEAD

=======
>>>>>>> c537e3b0c7b66e73f1ee42f05860c304dd967e1f
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 16: REQUIRED SQL QUERIES
-- Connected as: SYSTEM
-- =====================================================


-- -----------------------------------------------------
-- QUERY 1: CONFIRMED RESERVATIONS WITHIN A DATE RANGE
-- Concepts: WHERE, BETWEEN, ORDER BY
-- -----------------------------------------------------

SELECT *
FROM RESERVATIONS
WHERE RESERVATION_STATUS = 'CONFIRMED'
AND CHECK_IN_DATE BETWEEN
    DATE '2026-12-01' AND DATE '2026-12-31'
ORDER BY CHECK_IN_DATE;


-- -----------------------------------------------------
-- QUERY 2: FIND GUESTS FROM SELECTED CITIES
-- Concepts: IN, LIKE
-- -----------------------------------------------------

SELECT
    GUEST_ID,
    FIRST_NAME,
    LAST_NAME,
    EMAIL,
    CITY
FROM GUESTS
WHERE CITY IN ('Islamabad', 'Lahore')
AND EMAIL LIKE '%@example.com'
ORDER BY FIRST_NAME;


-- -----------------------------------------------------
-- QUERY 3: UPPERCASE GUEST NAMES AND STAY DURATION
-- Concepts: UPPER, CONCATENATION, DATE ARITHMETIC
-- -----------------------------------------------------

SELECT
    G.GUEST_ID,
    UPPER(G.FIRST_NAME || ' ' || G.LAST_NAME)
        AS GUEST_NAME,
    R.RESERVATION_ID,
    R.CHECK_OUT_DATE - R.CHECK_IN_DATE
        AS STAY_DAYS
FROM GUESTS G
INNER JOIN RESERVATIONS R
    ON G.GUEST_ID = R.GUEST_ID
ORDER BY G.GUEST_ID;


-- -----------------------------------------------------
-- QUERY 4: CATEGORIZE RESERVATIONS
-- Concepts: CASE, ORDER BY
-- -----------------------------------------------------

SELECT
    RESERVATION_ID,
    RESERVATION_STATUS,

    CASE
        WHEN RESERVATION_STATUS = 'CONFIRMED'
            THEN 'BOOKING APPROVED'

        WHEN RESERVATION_STATUS = 'CANCELLED'
            THEN 'BOOKING CANCELLED'

        WHEN RESERVATION_STATUS = 'PENDING'
            THEN 'AWAITING APPROVAL'

        ELSE 'OTHER STATUS'
    END AS BOOKING_DESCRIPTION

FROM RESERVATIONS
ORDER BY RESERVATION_ID;


-- -----------------------------------------------------
-- QUERY 5: TOTAL PAYMENTS PER RESERVATION
-- Concepts: SUM, GROUP BY
-- -----------------------------------------------------

SELECT
    RESERVATION_ID,
    SUM(AMOUNT) AS TOTAL_PAID
FROM PAYMENTS
WHERE PAYMENT_STATUS = 'COMPLETED'
GROUP BY RESERVATION_ID
ORDER BY RESERVATION_ID;


-- -----------------------------------------------------
-- QUERY 6: ROOM TYPES WITH AVERAGE RATE ABOVE 10000
-- Concepts: AVG, GROUP BY, HAVING, JOIN
-- -----------------------------------------------------

SELECT
    RT.TYPE_NAME,
    AVG(RR.NIGHTLY_RATE) AS AVERAGE_RATE
FROM ROOM_TYPES RT

INNER JOIN ROOMS RM
    ON RT.ROOM_TYPE_ID = RM.ROOM_TYPE_ID

INNER JOIN RESERVATION_ROOMS RR
    ON RM.ROOM_ID = RR.ROOM_ID

GROUP BY RT.TYPE_NAME

HAVING AVG(RR.NIGHTLY_RATE) > 10000

ORDER BY AVERAGE_RATE DESC;


-- -----------------------------------------------------
-- QUERY 7: GUEST, RESERVATION AND PAYMENT DETAILS
-- Concepts: MULTIPLE INNER JOINS
-- -----------------------------------------------------

SELECT
    G.GUEST_ID,
    G.FIRST_NAME,
    G.LAST_NAME,
    R.RESERVATION_ID,
    R.CHECK_IN_DATE,
    R.CHECK_OUT_DATE,
    P.AMOUNT,
    P.PAYMENT_METHOD,
    P.PAYMENT_STATUS

FROM GUESTS G

INNER JOIN RESERVATIONS R
    ON G.GUEST_ID = R.GUEST_ID

INNER JOIN PAYMENTS P
    ON R.RESERVATION_ID = P.RESERVATION_ID

ORDER BY R.RESERVATION_ID;


-- -----------------------------------------------------
-- QUERY 8: DISPLAY ALL ROOMS AND HOUSEKEEPING TASKS
-- Concepts: LEFT OUTER JOIN
-- -----------------------------------------------------

SELECT
    RM.ROOM_ID,
    RM.ROOM_NUMBER,
    H.TASK_ID,
    H.TASK_DATE,
    H.TASK_STATUS

FROM ROOMS RM

LEFT OUTER JOIN HOUSEKEEPING_TASKS H
    ON RM.ROOM_ID = H.ROOM_ID

ORDER BY RM.ROOM_ID;


-- -----------------------------------------------------
-- QUERY 9: DISPLAY EMPLOYEES AND THEIR MANAGERS
-- Concepts: SELF JOIN
-- -----------------------------------------------------

SELECT
    E.EMPLOYEE_ID,
    E.FIRST_NAME AS EMPLOYEE_NAME,
    E.JOB_TITLE,
    M.FIRST_NAME AS MANAGER_NAME

FROM EMPLOYEES E

LEFT JOIN EMPLOYEES M
    ON E.MANAGER_ID = M.EMPLOYEE_ID

ORDER BY E.EMPLOYEE_ID;


-- -----------------------------------------------------
-- QUERY 10: RESERVATIONS WITH ABOVE-AVERAGE PAYMENTS
-- Concepts: NESTED SUBQUERY, GROUP BY, HAVING
-- -----------------------------------------------------

SELECT
    RESERVATION_ID,
    SUM(AMOUNT) AS TOTAL_PAID

FROM PAYMENTS

WHERE PAYMENT_STATUS = 'COMPLETED'

GROUP BY RESERVATION_ID

HAVING SUM(AMOUNT) >
(
    SELECT AVG(TOTAL_AMOUNT)
    FROM
    (
        SELECT
            SUM(AMOUNT) AS TOTAL_AMOUNT

        FROM PAYMENTS

        WHERE PAYMENT_STATUS = 'COMPLETED'

        GROUP BY RESERVATION_ID
    )
)

ORDER BY TOTAL_PAID DESC;


-- -----------------------------------------------------
-- QUERY 11: FIND GUESTS WHO BOOKED DELUXE KING ROOMS
-- Concepts: MULTI-ROW SUBQUERY, IN
-- -----------------------------------------------------

SELECT
    GUEST_ID,
    FIRST_NAME,
    LAST_NAME

FROM GUESTS

WHERE GUEST_ID IN
(
    SELECT GUEST_ID

    FROM RESERVATIONS

    WHERE RESERVATION_ID IN
    (
        SELECT RR.RESERVATION_ID

        FROM RESERVATION_ROOMS RR

        INNER JOIN ROOMS RM
            ON RR.ROOM_ID = RM.ROOM_ID

        INNER JOIN ROOM_TYPES RT
            ON RM.ROOM_TYPE_ID = RT.ROOM_TYPE_ID

        WHERE RT.TYPE_NAME = 'Deluxe King'
    )
)

ORDER BY GUEST_ID;


-- -----------------------------------------------------
-- QUERY 12: FIND GUESTS WITH CONFIRMED RESERVATIONS
-- Concepts: CORRELATED SUBQUERY, EXISTS
-- -----------------------------------------------------

SELECT
    G.GUEST_ID,
    G.FIRST_NAME,
    G.LAST_NAME

FROM GUESTS G

WHERE EXISTS
(
    SELECT 1

    FROM RESERVATIONS R

    WHERE R.GUEST_ID = G.GUEST_ID

    AND R.RESERVATION_STATUS = 'CONFIRMED'
)

ORDER BY G.GUEST_ID;


-- -----------------------------------------------------
-- QUERY 13: COMBINE GUEST CITIES AND SERVICE NAMES
-- Concepts: UNION
-- -----------------------------------------------------

SELECT CITY AS RESULT_NAME
FROM GUESTS
WHERE CITY IS NOT NULL

UNION

SELECT SERVICE_NAME AS RESULT_NAME
FROM HOTEL_SERVICES

ORDER BY RESULT_NAME;


-- -----------------------------------------------------
-- QUERY 14: INSERT HOUSEKEEPING TASK USING SELECT
-- Concepts: INSERT INTO SELECT
-- -----------------------------------------------------

-- Select an existing room automatically.
-- Employee ID is NULL because it is optional.
-- Avoid inserting the same demonstration task twice.

INSERT INTO HOUSEKEEPING_TASKS
(
    TASK_ID,
    ROOM_ID,
    EMPLOYEE_ID,
    TASK_DATE,
    TASK_STATUS,
    NOTES
)

SELECT
    13001,
    RM.ROOM_ID,
    NULL,
    SYSDATE,
    'PENDING',
    'Scheduled room inspection'

FROM ROOMS RM

WHERE RM.ROOM_ID =
(
    SELECT MIN(ROOM_ID)
    FROM ROOMS
)

AND NOT EXISTS
(
    SELECT 1
    FROM HOUSEKEEPING_TASKS H
    WHERE H.TASK_ID = 13001
);


-- Verify the inserted housekeeping task.

SELECT *
FROM HOUSEKEEPING_TASKS
WHERE TASK_ID = 13001;


-- Save the insertion.

COMMIT;


-- -----------------------------------------------------
-- QUERY 15: DISPLAY RECEPTIONIST VIEW
-- Concepts: CREATE VIEW, SELECT
-- View was already created in Step 13.
-- -----------------------------------------------------

SELECT *
FROM RECEPTIONIST_VIEW
ORDER BY RESERVATION_ID;


-- -----------------------------------------------------
-- QUERY 16: DISPLAY MANAGER VIEW
-- Concepts: CREATE VIEW, SELECT
-- View was already created in Step 13.
-- -----------------------------------------------------

SELECT *
FROM MANAGER_VIEW
ORDER BY ROOM_TYPE_ID;


-- =====================================================
-- END OF 16 REQUIRED SQL QUERIES
<<<<<<< HEAD
-- =====================================================
=======
-- =====================================================
>>>>>>> c537e3b0c7b66e73f1ee42f05860c304dd967e1f
