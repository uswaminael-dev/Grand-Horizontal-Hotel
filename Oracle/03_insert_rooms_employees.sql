
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 3: INSERT ROOMS AND EMPLOYEES
-- =====================================================


-- =====================================================
-- PART A: INSERT DATA INTO ROOMS
-- =====================================================

-- WHY ARE WE INSERTING THIS DATA?
-- Our hotel needs individual rooms.
-- Each room belongs to an existing room category.
--
-- room_type_id is a FOREIGN KEY.
-- It references ROOM_TYPES(room_type_id).
--
-- IMPORTANT:
-- The ROOM_TYPES table must already contain
-- the referenced IDs.


INSERT ALL
    INTO ROOMS VALUES (201, '101', 1, 1, 'AVAILABLE')
    INTO ROOMS VALUES (202, '102', 2, 1, 'AVAILABLE')
    INTO ROOMS VALUES (203, '103', 3, 1, 'AVAILABLE')
    INTO ROOMS VALUES (204, '104', 4, 1, 'AVAILABLE')
    INTO ROOMS VALUES (205, '105', 5, 1, 'AVAILABLE')

    INTO ROOMS VALUES (206, '201', 6, 2, 'AVAILABLE')
    INTO ROOMS VALUES (207, '202', 7, 2, 'AVAILABLE')
    INTO ROOMS VALUES (208, '203', 8, 2, 'AVAILABLE')
    INTO ROOMS VALUES (209, '204', 9, 2, 'AVAILABLE')
    INTO ROOMS VALUES (210, '205', 10, 2, 'AVAILABLE')

    INTO ROOMS VALUES (211, '301', 11, 3, 'AVAILABLE')
    INTO ROOMS VALUES (212, '302', 12, 3, 'AVAILABLE')
    INTO ROOMS VALUES (213, '303', 13, 3, 'AVAILABLE')
    INTO ROOMS VALUES (214, '304', 14, 3, 'AVAILABLE')
    INTO ROOMS VALUES (215, '305', 15, 3, 'AVAILABLE')

SELECT 1 FROM DUAL;


-- =====================================================
-- PART B: INSERT DATA INTO EMPLOYEES
-- =====================================================

-- WHY ARE WE INSERTING THIS DATA?
-- Our hotel needs employees to manage operations.
--
-- department_id is a FOREIGN KEY referencing DEPARTMENTS.
--
-- manager_id is a SELF-REFERENCING FOREIGN KEY.
-- It references employee_id in the SAME table.
--
-- We insert the general manager first because
-- other employees will reference this manager.


-- FIRST INSERT THE GENERAL MANAGER
-- NULL means this employee has no direct manager
-- recorded in our employee hierarchy.

INSERT INTO EMPLOYEES
(
    employee_id,
    department_id,
    manager_id,
    first_name,
    last_name,
    job_title,
    email,
    salary
)
VALUES
(
    201,
    15,
    NULL,
    'Omar',
    'Ahmed',
    'General Manager',
    'omar201@grandhorizon.example',
    180000
);


-- NOW INSERT THE REMAINING 14 EMPLOYEES
-- All these employees report directly to employee 201.
--
-- Their manager_id = 201 references Omar Ahmed.
-- This demonstrates the recursive relationship.


INSERT ALL
    INTO EMPLOYEES VALUES
    (202, 1, 201, 'Sara', 'Khan', 'Receptionist', 'sara202@grandhorizon.example', 55000)

    INTO EMPLOYEES VALUES
    (203, 2, 201, 'Ali', 'Raza', 'Housekeeping Supervisor', 'ali203@grandhorizon.example', 65000)

    INTO EMPLOYEES VALUES
    (204, 3, 201, 'Fatima', 'Malik', 'Restaurant Manager', 'fatima204@grandhorizon.example', 85000)

    INTO EMPLOYEES VALUES
    (205, 4, 201, 'Hamza', 'Iqbal', 'HR Officer', 'hamza205@grandhorizon.example', 60000)

    INTO EMPLOYEES VALUES
    (206, 5, 201, 'Ayesha', 'Sheikh', 'Accountant', 'ayesha206@grandhorizon.example', 70000)

    INTO EMPLOYEES VALUES
    (207, 6, 201, 'Bilal', 'Hussain', 'Security Officer', 'bilal207@grandhorizon.example', 45000)

    INTO EMPLOYEES VALUES
    (208, 7, 201, 'Noor', 'Fatima', 'Maintenance Officer', 'noor208@grandhorizon.example', 50000)

    INTO EMPLOYEES VALUES
    (209, 8, 201, 'Hassan', 'Ali', 'Marketing Officer', 'hassan209@grandhorizon.example', 65000)

    INTO EMPLOYEES VALUES
    (210, 9, 201, 'Mariam', 'Shah', 'IT Support Officer', 'mariam210@grandhorizon.example', 75000)

    INTO EMPLOYEES VALUES
    (211, 10, 201, 'Daniyal', 'Khan', 'Sales Executive', 'daniyal211@grandhorizon.example', 55000)

    INTO EMPLOYEES VALUES
    (212, 11, 201, 'Amna', 'Ahmed', 'Chef', 'amna212@grandhorizon.example', 60000)

    INTO EMPLOYEES VALUES
    (213, 12, 201, 'Zainab', 'Raza', 'Laundry Officer', 'zainab213@grandhorizon.example', 40000)

    INTO EMPLOYEES VALUES
    (214, 13, 201, 'Usman', 'Malik', 'Customer Relations Officer', 'usman214@grandhorizon.example', 50000)

    INTO EMPLOYEES VALUES
    (215, 14, 201, 'Hira', 'Sheikh', 'Procurement Officer', 'hira215@grandhorizon.example', 58000)

SELECT 1 FROM DUAL;


-- =====================================================
-- PART C: SAVE THE INSERTED DATA
-- =====================================================

COMMIT;


-- =====================================================
-- END OF STEP 3
-- =====================================================


-- Check total rooms
SELECT COUNT(*) AS TOTAL_ROOMS
FROM ROOMS;


-- Check total employees
SELECT COUNT(*) AS TOTAL_EMPLOYEES
FROM EMPLOYEES;


-- Display all rooms with their room categories
SELECT
    R.ROOM_NUMBER,
    RT.TYPE_NAME,
    RT.BASE_PRICE,
    R.ROOM_STATUS
FROM ROOMS R
JOIN ROOM_TYPES RT
    ON R.ROOM_TYPE_ID = RT.ROOM_TYPE_ID
ORDER BY R.ROOM_ID;


-- Display employees with their managers
SELECT
    E.EMPLOYEE_ID,
    E.FIRST_NAME || ' ' || E.LAST_NAME AS EMPLOYEE_NAME,
    M.FIRST_NAME || ' ' || M.LAST_NAME AS MANAGER_NAME
FROM EMPLOYEES E
LEFT JOIN EMPLOYEES M
    ON E.MANAGER_ID = M.EMPLOYEE_ID
ORDER BY E.EMPLOYEE_ID;



