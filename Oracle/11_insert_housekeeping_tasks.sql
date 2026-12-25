
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 11: INSERT HOUSEKEEPING TASK DATA
-- =====================================================


INSERT INTO HOUSEKEEPING_TASKS
(
    task_id,
    room_id,
    employee_id,
    task_date,
    task_status,
    notes
)

SELECT
    11000 + task_no,
    room_id,
    employee_id,
    TRUNC(SYSDATE) - MOD(task_no, 30),

    CASE
        WHEN MOD(task_no, 3) = 0
            THEN 'COMPLETED'
        WHEN MOD(task_no, 3) = 1
            THEN 'PENDING'
        ELSE 'IN_PROGRESS'
    END,

    CASE
        WHEN MOD(task_no, 3) = 0
            THEN 'Room cleaning completed'
        WHEN MOD(task_no, 3) = 1
            THEN 'Room cleaning scheduled'
        ELSE 'Room cleaning in progress'
    END

FROM
(
    SELECT
        r.room_id,
        e.employee_id,
        ROW_NUMBER() OVER (
            ORDER BY r.room_id, e.employee_id
        ) AS task_no

    FROM ROOMS r
    CROSS JOIN EMPLOYEES e
)

WHERE task_no <= 50;


-- Save all housekeeping records.

COMMIT;


-- =====================================================
-- VERIFICATION QUERIES
-- =====================================================

-- 1. Count total housekeeping tasks.

SELECT COUNT(*) AS TOTAL_TASKS
FROM HOUSEKEEPING_TASKS;


-- 2. Display all housekeeping tasks.

SELECT *
FROM HOUSEKEEPING_TASKS
ORDER BY TASK_ID;


-- 3. Count tasks according to their status.

SELECT
    TASK_STATUS,
    COUNT(*) AS TOTAL_TASKS
FROM HOUSEKEEPING_TASKS
GROUP BY TASK_STATUS
ORDER BY TASK_STATUS;


-- 4. Display housekeeping tasks with room numbers.

SELECT
    H.TASK_ID,
    R.ROOM_NUMBER,
    H.TASK_DATE,
    H.TASK_STATUS,
    H.NOTES
FROM HOUSEKEEPING_TASKS H
INNER JOIN ROOMS R
    ON H.ROOM_ID = R.ROOM_ID
ORDER BY H.TASK_ID;


-- 5. Display housekeeping tasks with employee names.

SELECT
    H.TASK_ID,
    E.FIRST_NAME,
    E.LAST_NAME,
    H.TASK_DATE,
    H.TASK_STATUS,
    H.NOTES
FROM HOUSEKEEPING_TASKS H
INNER JOIN EMPLOYEES E
    ON H.EMPLOYEE_ID = E.EMPLOYEE_ID
ORDER BY H.TASK_ID;


-- 6. Display pending housekeeping tasks.

SELECT *
FROM HOUSEKEEPING_TASKS
WHERE TASK_STATUS = 'PENDING';


-- =====================================================
-- END OF HOUSEKEEPING TASK INSERTION
-- =====================================================
