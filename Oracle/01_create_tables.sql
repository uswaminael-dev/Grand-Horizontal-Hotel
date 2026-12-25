-- 1. GUESTS
CREATE TABLE GUESTS (
    guest_id NUMBER PRIMARY KEY,
    first_name VARCHAR2(50) NOT NULL,
    last_name VARCHAR2(50) NOT NULL,
    email VARCHAR2(100) UNIQUE,
    phone VARCHAR2(20) NOT NULL,
    national_id VARCHAR2(30) UNIQUE,
    city VARCHAR2(50)
);

-- 2. ROOM_TYPES
CREATE TABLE ROOM_TYPES (
    room_type_id NUMBER PRIMARY KEY,
    type_name VARCHAR2(50) UNIQUE NOT NULL,
    description VARCHAR2(200),
    capacity NUMBER NOT NULL,
    base_price NUMBER(10,2) NOT NULL,

    CONSTRAINT chk_room_capacity
    CHECK (capacity > 0),

    CONSTRAINT chk_room_price
    CHECK (base_price >= 0)
);


-- 3. DEPARTMENTS
CREATE TABLE DEPARTMENTS (
    department_id NUMBER PRIMARY KEY,
    department_name VARCHAR2(60) UNIQUE NOT NULL,
    description VARCHAR2(200)
);


-- 4. HOTEL_SERVICES
CREATE TABLE HOTEL_SERVICES (
    service_id NUMBER PRIMARY KEY,
    service_name VARCHAR2(60) UNIQUE NOT NULL,
    service_price NUMBER(10,2) NOT NULL,
    description VARCHAR2(200),

    CONSTRAINT chk_service_price
    CHECK (service_price >= 0)
);


-- 5. ROOMS
CREATE TABLE ROOMS (
    room_id NUMBER PRIMARY KEY,
    room_number VARCHAR2(10) UNIQUE NOT NULL,
    room_type_id NUMBER NOT NULL,
    floor_number NUMBER,
    room_status VARCHAR2(20) DEFAULT 'AVAILABLE',

    CONSTRAINT fk_room_type
    FOREIGN KEY (room_type_id)
    REFERENCES ROOM_TYPES(room_type_id),

    CONSTRAINT chk_room_status
    CHECK (room_status IN
    ('AVAILABLE', 'OCCUPIED', 'MAINTENANCE'))
);


-- 6. EMPLOYEES
CREATE TABLE EMPLOYEES (
    employee_id NUMBER PRIMARY KEY,
    department_id NUMBER NOT NULL,
    manager_id NUMBER,
    first_name VARCHAR2(50) NOT NULL,
    last_name VARCHAR2(50) NOT NULL,
    job_title VARCHAR2(50) NOT NULL,
    email VARCHAR2(100) UNIQUE,
    salary NUMBER(10,2),

    CONSTRAINT fk_emp_department
    FOREIGN KEY (department_id)
    REFERENCES DEPARTMENTS(department_id),

    CONSTRAINT fk_emp_manager
    FOREIGN KEY (manager_id)
    REFERENCES EMPLOYEES(employee_id),

    CONSTRAINT chk_emp_salary
    CHECK (salary >= 0)
);


-- 7. RESERVATIONS
CREATE TABLE RESERVATIONS (
    reservation_id NUMBER PRIMARY KEY,
    guest_id NUMBER NOT NULL,
    booking_date DATE DEFAULT SYSDATE,
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    reservation_status VARCHAR2(20) DEFAULT 'PENDING',
    number_of_guests NUMBER NOT NULL,

    CONSTRAINT fk_res_guest
    FOREIGN KEY (guest_id)
    REFERENCES GUESTS(guest_id),

    CONSTRAINT chk_res_dates
    CHECK (check_out_date > check_in_date),

    CONSTRAINT chk_res_guests
    CHECK (number_of_guests > 0),

    CONSTRAINT chk_res_status
    CHECK (reservation_status IN
    ('PENDING', 'CONFIRMED', 'CANCELLED',
     'CHECKED_IN', 'COMPLETED'))
);


-- 8. RESERVATION_ROOMS
CREATE TABLE RESERVATION_ROOMS (
    reservation_id NUMBER,
    room_id NUMBER,
    nightly_rate NUMBER(10,2) NOT NULL,

    CONSTRAINT pk_reservation_rooms
    PRIMARY KEY (reservation_id, room_id),

    CONSTRAINT fk_rr_reservation
    FOREIGN KEY (reservation_id)
    REFERENCES RESERVATIONS(reservation_id),

    CONSTRAINT fk_rr_room
    FOREIGN KEY (room_id)
    REFERENCES ROOMS(room_id),

    CONSTRAINT chk_nightly_rate
    CHECK (nightly_rate >= 0)
);


-- 9. PAYMENTS
CREATE TABLE PAYMENTS (
    payment_id NUMBER PRIMARY KEY,
    reservation_id NUMBER NOT NULL,
    payment_date DATE DEFAULT SYSDATE,
    amount NUMBER(10,2) NOT NULL,
    payment_method VARCHAR2(20),
    payment_status VARCHAR2(20) DEFAULT 'PENDING',

    CONSTRAINT fk_payment_reservation
    FOREIGN KEY (reservation_id)
    REFERENCES RESERVATIONS(reservation_id),

    CONSTRAINT chk_payment_amount
    CHECK (amount > 0),

    CONSTRAINT chk_payment_method
    CHECK (payment_method IN
    ('CASH', 'CARD', 'BANK_TRANSFER')),

    CONSTRAINT chk_payment_status
    CHECK (payment_status IN
    ('PENDING', 'COMPLETED', 'FAILED', 'REFUNDED'))
);


-- 10. SERVICE_REQUESTS
CREATE TABLE SERVICE_REQUESTS (
    request_id NUMBER PRIMARY KEY,
    guest_id NUMBER NOT NULL,
    service_id NUMBER NOT NULL,
    request_date DATE DEFAULT SYSDATE,
    quantity NUMBER DEFAULT 1,
    request_status VARCHAR2(20) DEFAULT 'PENDING',

    CONSTRAINT fk_request_guest
    FOREIGN KEY (guest_id)
    REFERENCES GUESTS(guest_id),

    CONSTRAINT fk_request_service
    FOREIGN KEY (service_id)
    REFERENCES HOTEL_SERVICES(service_id),

    CONSTRAINT chk_service_quantity
    CHECK (quantity > 0),

    CONSTRAINT chk_request_status
    CHECK (request_status IN
    ('PENDING', 'IN_PROGRESS', 'COMPLETED', 'CANCELLED'))
);


-- 11. HOUSEKEEPING_TASKS
CREATE TABLE HOUSEKEEPING_TASKS (
    task_id NUMBER PRIMARY KEY,
    room_id NUMBER NOT NULL,
    employee_id NUMBER,
    task_date DATE DEFAULT SYSDATE,
    task_status VARCHAR2(20) DEFAULT 'PENDING',
    notes VARCHAR2(200),

    CONSTRAINT fk_task_room
    FOREIGN KEY (room_id)
    REFERENCES ROOMS(room_id),

    CONSTRAINT fk_task_employee
    FOREIGN KEY (employee_id)
    REFERENCES EMPLOYEES(employee_id),

    CONSTRAINT chk_task_status
    CHECK (task_status IN
    ('PENDING', 'IN_PROGRESS', 'COMPLETED'))
);


-- 12. REVIEWS
CREATE TABLE REVIEWS (
    review_id NUMBER PRIMARY KEY,
    guest_id NUMBER NOT NULL,
    reservation_id NUMBER NOT NULL,
    rating NUMBER NOT NULL,
    comments VARCHAR2(500),
    review_date DATE DEFAULT SYSDATE,

    CONSTRAINT fk_review_guest
    FOREIGN KEY (guest_id)
    REFERENCES GUESTS(guest_id),

    CONSTRAINT fk_review_reservation
    FOREIGN KEY (reservation_id)
    REFERENCES RESERVATIONS(reservation_id),

    CONSTRAINT chk_review_rating
    CHECK (rating BETWEEN 1 AND 5)
);


--counting total tables
SELECT COUNT(*) AS HOTEL_TABLES_CREATED
FROM user_tables
WHERE table_name IN (
    'GUESTS',
    'ROOM_TYPES',
    'DEPARTMENTS',
    'HOTEL_SERVICES',
    'ROOMS',
    'EMPLOYEES',
    'RESERVATIONS',
    'RESERVATION_ROOMS',
    'PAYMENTS',
    'SERVICE_REQUESTS',
    'HOUSEKEEPING_TASKS',
    'REVIEWS'
);


