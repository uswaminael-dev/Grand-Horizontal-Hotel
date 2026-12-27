<<<<<<< HEAD

=======
>>>>>>> c537e3b0c7b66e73f1ee42f05860c304dd967e1f
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 17: TRANSACTION MANAGEMENT
-- Connected as: SYSTEM
-- =====================================================

-- Transaction management demonstrates:
-- 1. COMMIT
-- 2. ROLLBACK
-- 3. SAVEPOINT
-- 4. ROLLBACK TO SAVEPOINT

-- Use HOUSEKEEPING_TASKS for safe demonstrations.


-- -----------------------------------------------------
-- PART 1: COMMIT DEMONSTRATION
-- -----------------------------------------------------

-- Insert a new housekeeping task.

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
    17001,
    MIN(ROOM_ID),
    NULL,
    SYSDATE,
    'PENDING',
    'Transaction COMMIT demonstration'
FROM ROOMS
WHERE NOT EXISTS
(
    SELECT 1
    FROM HOUSEKEEPING_TASKS
    WHERE TASK_ID = 17001
);

-- Permanently save the inserted record.

COMMIT;


-- Verify committed record.

SELECT *
FROM HOUSEKEEPING_TASKS
WHERE TASK_ID = 17001;


-- -----------------------------------------------------
-- PART 2: ROLLBACK DEMONSTRATION
-- -----------------------------------------------------

-- Insert another temporary housekeeping task.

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
    17002,
    MIN(ROOM_ID),
    NULL,
    SYSDATE,
    'PENDING',
    'Transaction ROLLBACK demonstration'
FROM ROOMS
WHERE NOT EXISTS
(
    SELECT 1
    FROM HOUSEKEEPING_TASKS
    WHERE TASK_ID = 17002
);

-- Undo the uncommitted insertion.

ROLLBACK;


-- Verify that the record does not exist.

SELECT *
FROM HOUSEKEEPING_TASKS
WHERE TASK_ID = 17002;


-- -----------------------------------------------------
-- PART 3: SAVEPOINT DEMONSTRATION
-- -----------------------------------------------------

-- Insert a task for the savepoint demonstration.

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
    17003,
    MIN(ROOM_ID),
    NULL,
    SYSDATE,
    'PENDING',
    'Original housekeeping task description'
FROM ROOMS
WHERE NOT EXISTS
(
    SELECT 1
    FROM HOUSEKEEPING_TASKS
    WHERE TASK_ID = 17003
);


-- Create a savepoint.

SAVEPOINT TASK_SAVEPOINT;


-- Modify the task after creating the savepoint.

UPDATE HOUSEKEEPING_TASKS
SET NOTES = 'Updated task description'
WHERE TASK_ID = 17003;


-- Undo only the update.

ROLLBACK TO TASK_SAVEPOINT;


-- Save the original insertion.

COMMIT;


-- Verify that the original description remains.

SELECT *
FROM HOUSEKEEPING_TASKS
WHERE TASK_ID = 17003;


-- -----------------------------------------------------
-- PART 4: FINAL TRANSACTION VERIFICATION
-- -----------------------------------------------------

-- Verify all transaction demonstration records.

SELECT
    TASK_ID,
    ROOM_ID,
    TASK_STATUS,
    NOTES
FROM HOUSEKEEPING_TASKS
WHERE TASK_ID IN (17001, 17002, 17003)
ORDER BY TASK_ID;


-- =====================================================
-- END OF TRANSACTION MANAGEMENT
-- =====================================================


SELECT
    TABLE_NAME,
    COLUMN_NAME,
    DATA_TYPE,
    NULLABLE
FROM USER_TAB_COLUMNS
WHERE TABLE_NAME IN (
    'DEPARTMENTS',
    'EMPLOYEES',
    'GUESTS',
    'HOTEL_SERVICES',
    'HOUSEKEEPING_TASKS',
    'PAYMENTS',
    'RESERVATIONS',
    'RESERVATION_ROOMS',
    'REVIEWS',
    'ROOMS',
    'ROOM_TYPES',
    'SERVICE_REQUESTS'
)
ORDER BY TABLE_NAME, COLUMN_ID;