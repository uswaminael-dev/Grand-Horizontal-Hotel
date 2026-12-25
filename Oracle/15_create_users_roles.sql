
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 15: CREATE USERS, ROLES AND PERMISSIONS
-- Connected as: SYSTEM
-- =====================================================


-- -----------------------------------------------------
-- 1. CREATE RECEPTIONIST ROLE
-- -----------------------------------------------------

CREATE ROLE RECEPTIONIST_ROLE;


-- -----------------------------------------------------
-- 2. CREATE MANAGER ROLE
-- -----------------------------------------------------

CREATE ROLE MANAGER_ROLE;


-- -----------------------------------------------------
-- 3. CREATE RECEPTIONIST USER
-- -----------------------------------------------------

CREATE USER RECEPTIONIST_USER
IDENTIFIED BY "Receptionist#2026";


-- -----------------------------------------------------
-- 4. CREATE MANAGER USER
-- -----------------------------------------------------

CREATE USER MANAGER_USER
IDENTIFIED BY "Manager#2026";


-- -----------------------------------------------------
-- 5. GRANT LOGIN PERMISSION TO ROLES
-- -----------------------------------------------------

GRANT CREATE SESSION TO RECEPTIONIST_ROLE;

GRANT CREATE SESSION TO MANAGER_ROLE;


-- -----------------------------------------------------
-- 6. RECEPTIONIST ROLE PERMISSIONS
-- -----------------------------------------------------

-- Access to receptionist view.

GRANT SELECT ON SYSTEM.RECEPTIONIST_VIEW
TO RECEPTIONIST_ROLE;


-- Access to guest information.

GRANT SELECT ON SYSTEM.GUESTS
TO RECEPTIONIST_ROLE;


-- Access to room information.

GRANT SELECT ON SYSTEM.ROOMS
TO RECEPTIONIST_ROLE;


-- Access to available hotel services.

GRANT SELECT ON SYSTEM.HOTEL_SERVICES
TO RECEPTIONIST_ROLE;


-- Allow receptionist to update reservation status only.

GRANT UPDATE (RESERVATION_STATUS)
ON SYSTEM.RESERVATIONS
TO RECEPTIONIST_ROLE;


-- -----------------------------------------------------
-- 7. MANAGER ROLE PERMISSIONS
-- -----------------------------------------------------

-- Access to both database views.

GRANT SELECT ON SYSTEM.RECEPTIONIST_VIEW
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.MANAGER_VIEW
TO MANAGER_ROLE;


-- Access to all hotel tables for reporting.

GRANT SELECT ON SYSTEM.GUESTS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.ROOM_TYPES
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.ROOMS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.DEPARTMENTS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.EMPLOYEES
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.RESERVATIONS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.RESERVATION_ROOMS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.PAYMENTS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.HOTEL_SERVICES
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.SERVICE_REQUESTS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.HOUSEKEEPING_TASKS
TO MANAGER_ROLE;

GRANT SELECT ON SYSTEM.REVIEWS
TO MANAGER_ROLE;


-- -----------------------------------------------------
-- 8. ASSIGN ROLES TO USERS
-- -----------------------------------------------------

GRANT RECEPTIONIST_ROLE TO RECEPTIONIST_USER;

GRANT MANAGER_ROLE TO MANAGER_USER;


-- =====================================================
-- 9. VERIFY CREATED USERS
-- =====================================================

SELECT
    USERNAME,
    ACCOUNT_STATUS
FROM DBA_USERS
WHERE USERNAME IN (
    'RECEPTIONIST_USER',
    'MANAGER_USER'
);


-- =====================================================
-- 10. VERIFY CREATED ROLES
-- =====================================================

SELECT ROLE
FROM DBA_ROLES
WHERE ROLE IN (
    'RECEPTIONIST_ROLE',
    'MANAGER_ROLE'
);


-- =====================================================
-- 11. VERIFY ROLE ASSIGNMENTS
-- =====================================================

SELECT
    GRANTEE,
    GRANTED_ROLE
FROM DBA_ROLE_PRIVS
WHERE GRANTEE IN (
    'RECEPTIONIST_USER',
    'MANAGER_USER'
);


-- =====================================================
-- 12. VERIFY OBJECT PERMISSIONS
-- =====================================================

SELECT
    GRANTEE,
    TABLE_NAME,
    PRIVILEGE
FROM DBA_TAB_PRIVS
WHERE GRANTEE IN (
    'RECEPTIONIST_ROLE',
    'MANAGER_ROLE'
)
ORDER BY GRANTEE, TABLE_NAME, PRIVILEGE;


-- =====================================================
-- 13. VERIFY ROLE SYSTEM PRIVILEGES
-- =====================================================

SELECT
    GRANTEE,
    PRIVILEGE
FROM DBA_SYS_PRIVS
WHERE GRANTEE IN (
    'RECEPTIONIST_ROLE',
    'MANAGER_ROLE'
)
ORDER BY GRANTEE, PRIVILEGE;


-- =====================================================
-- END OF USER AND ROLE CREATION
-- ====================================================


ALTER SESSION SET "_ORACLE_SCRIPT" = TRUE;

SELECT role FROM dba_roles WHERE role LIKE 'QUICK%';
