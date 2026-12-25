
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 12: INSERT REVIEW DATA
-- =====================================================


INSERT INTO REVIEWS
(
    review_id,
    guest_id,
    reservation_id,
    rating,
    comments,
    review_date
)

SELECT
    12000 + review_no,
    guest_id,
    reservation_id,

    CASE
        WHEN MOD(review_no, 5) = 0 THEN 5
        WHEN MOD(review_no, 5) = 1 THEN 4
        WHEN MOD(review_no, 5) = 2 THEN 3
        WHEN MOD(review_no, 5) = 3 THEN 5
        ELSE 4
    END,

    CASE
        WHEN MOD(review_no, 5) = 0
            THEN 'Excellent hotel experience and friendly staff'
        WHEN MOD(review_no, 5) = 1
            THEN 'Very comfortable room and good service'
        WHEN MOD(review_no, 5) = 2
            THEN 'Average experience with room for improvement'
        WHEN MOD(review_no, 5) = 3
            THEN 'Outstanding hospitality and cleanliness'
        ELSE
            'Good facilities and satisfactory service'
    END,

    TRUNC(SYSDATE) - MOD(review_no, 30)

FROM
(
    SELECT
        guest_id,
        reservation_id,
        ROW_NUMBER() OVER (
            ORDER BY reservation_id
        ) AS review_no
    FROM RESERVATIONS
)

WHERE review_no <= 50;


-- Save all review records.

COMMIT;


-- =====================================================
-- VERIFICATION QUERIES
-- =====================================================

-- 1. Count total reviews.

SELECT COUNT(*) AS TOTAL_REVIEWS
FROM REVIEWS;


-- 2. Display all reviews.

SELECT *
FROM REVIEWS
ORDER BY REVIEW_ID;


-- 3. Display reviews with guest names.

SELECT
    R.REVIEW_ID,
    G.FIRST_NAME,
    G.LAST_NAME,
    R.RATING,
    R.COMMENTS,
    R.REVIEW_DATE
FROM REVIEWS R
INNER JOIN GUESTS G
    ON R.GUEST_ID = G.GUEST_ID
ORDER BY R.REVIEW_ID;


-- 4. Calculate average guest rating.

SELECT
    ROUND(AVG(RATING), 2) AS AVERAGE_RATING
FROM REVIEWS;


-- 5. Count reviews according to rating.

SELECT
    RATING,
    COUNT(*) AS TOTAL_REVIEWS
FROM REVIEWS
GROUP BY RATING
ORDER BY RATING DESC;


-- 6. Display reviews with reservation details.

SELECT
    RV.REVIEW_ID,
    RV.RESERVATION_ID,
    G.FIRST_NAME,
    G.LAST_NAME,
    RV.RATING,
    RV.COMMENTS,
    RV.REVIEW_DATE
FROM REVIEWS RV
INNER JOIN RESERVATIONS R
    ON RV.RESERVATION_ID = R.RESERVATION_ID
INNER JOIN GUESTS G
    ON RV.GUEST_ID = G.GUEST_ID
ORDER BY RV.REVIEW_ID;


-- 7. Find reviews with ratings of 4 or above.

SELECT *
FROM REVIEWS
WHERE RATING >= 4
ORDER BY RATING DESC;


-- 8. Find reviews with ratings below 3.

SELECT *
FROM REVIEWS
WHERE RATING < 3
ORDER BY RATING;


-- =====================================================
-- END OF REVIEW INSERTION
-- =====================================================


SELECT 'GUESTS' AS TABLE_NAME, COUNT(*) AS TOTAL FROM GUESTS
UNION ALL
SELECT 'ROOM_TYPES', COUNT(*) FROM ROOM_TYPES
UNION ALL
SELECT 'ROOMS', COUNT(*) FROM ROOMS
UNION ALL
SELECT 'DEPARTMENTS', COUNT(*) FROM DEPARTMENTS
UNION ALL
SELECT 'EMPLOYEES', COUNT(*) FROM EMPLOYEES
UNION ALL
SELECT 'RESERVATIONS', COUNT(*) FROM RESERVATIONS
UNION ALL
SELECT 'RESERVATION_ROOMS', COUNT(*) FROM RESERVATION_ROOMS
UNION ALL
SELECT 'PAYMENTS', COUNT(*) FROM PAYMENTS
UNION ALL
SELECT 'HOTEL_SERVICES', COUNT(*) FROM HOTEL_SERVICES
UNION ALL
SELECT 'SERVICE_REQUESTS', COUNT(*) FROM SERVICE_REQUESTS
UNION ALL
SELECT 'HOUSEKEEPING_TASKS', COUNT(*) FROM HOUSEKEEPING_TASKS
UNION ALL
SELECT 'REVIEWS', COUNT(*) FROM REVIEWS;
