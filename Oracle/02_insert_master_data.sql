
-- ==================================================
-- GRAND HORIZON HOTEL
-- STEP 2: INSERT MASTER DATA
-- ==================================================


-- --------------------------------------------------
-- 1. INSERT DATA INTO GUESTS
-- --------------------------------------------------

-- INSERT ALL allows us to insert multiple records
-- into the same table in one statement.
--
-- guest_id is our PRIMARY KEY.
-- Every guest must have a different guest_id.
-- Email and national_id must also be unique.

INSERT ALL
    INTO GUESTS VALUES (101, 'Ayesha', 'Khan', 'ayesha101@example.com', '03001234501', 'TEST-GH-001', 'Islamabad')
    INTO GUESTS VALUES (102, 'Ali', 'Ahmed', 'ali102@example.com', '03001234502', 'TEST-GH-002', 'Lahore')
    INTO GUESTS VALUES (103, 'Fatima', 'Malik', 'fatima103@example.com', '03001234503', 'TEST-GH-003', 'Karachi')
    INTO GUESTS VALUES (104, 'Usman', 'Raza', 'usman104@example.com', '03001234504', 'TEST-GH-004', 'Islamabad')
    INTO GUESTS VALUES (105, 'Sara', 'Sheikh', 'sara105@example.com', '03001234505', 'TEST-GH-005', 'Rawalpindi')
    INTO GUESTS VALUES (106, 'Hamza', 'Iqbal', 'hamza106@example.com', '03001234506', 'TEST-GH-006', 'Lahore')
    INTO GUESTS VALUES (107, 'Zainab', 'Khan', 'zainab107@example.com', '03001234507', 'TEST-GH-007', 'Multan')
    INTO GUESTS VALUES (108, 'Bilal', 'Hussain', 'bilal108@example.com', '03001234508', 'TEST-GH-008', 'Peshawar')
    INTO GUESTS VALUES (109, 'Mariam', 'Ali', 'mariam109@example.com', '03001234509', 'TEST-GH-009', 'Islamabad')
    INTO GUESTS VALUES (110, 'Hassan', 'Raza', 'hassan110@example.com', '03001234510', 'TEST-GH-010', 'Faisalabad')
    INTO GUESTS VALUES (111, 'Noor', 'Fatima', 'noor111@example.com', '03001234511', 'TEST-GH-011', 'Karachi')
    INTO GUESTS VALUES (112, 'Ahmed', 'Malik', 'ahmed112@example.com', '03001234512', 'TEST-GH-012', 'Quetta')
    INTO GUESTS VALUES (113, 'Hira', 'Shah', 'hira113@example.com', '03001234513', 'TEST-GH-013', 'Lahore')
    INTO GUESTS VALUES (114, 'Daniyal', 'Khan', 'daniyal114@example.com', '03001234514', 'TEST-GH-014', 'Sialkot')
    INTO GUESTS VALUES (115, 'Amna', 'Ahmed', 'amna115@example.com', '03001234515', 'TEST-GH-015', 'Islamabad')
SELECT 1 FROM DUAL;


-- --------------------------------------------------
-- 2. INSERT DATA INTO ROOM_TYPES
-- --------------------------------------------------

-- This table describes the categories of rooms.
-- ROOMS will later refer to room_type_id.
--
-- capacity = maximum number of guests.
-- base_price = standard price per night.

INSERT ALL
    INTO ROOM_TYPES VALUES (1, 'Standard Single', 'Single bed room', 1, 5000)
    INTO ROOM_TYPES VALUES (2, 'Standard Double', 'Double bed room', 2, 7000)
    INTO ROOM_TYPES VALUES (3, 'Deluxe King', 'Deluxe room with king bed', 2, 12000)
    INTO ROOM_TYPES VALUES (4, 'Deluxe Twin', 'Deluxe room with twin beds', 2, 12500)
    INTO ROOM_TYPES VALUES (5, 'Executive Suite', 'Executive suite with lounge', 2, 18000)
    INTO ROOM_TYPES VALUES (6, 'Family Room', 'Room suitable for families', 4, 15000)
    INTO ROOM_TYPES VALUES (7, 'Presidential Suite', 'Luxury presidential suite', 4, 35000)
    INTO ROOM_TYPES VALUES (8, 'Junior Suite', 'Compact luxury suite', 2, 16000)
    INTO ROOM_TYPES VALUES (9, 'Business Room', 'Room with business workspace', 2, 11000)
    INTO ROOM_TYPES VALUES (10, 'Garden View', 'Room with garden view', 2, 13000)
    INTO ROOM_TYPES VALUES (11, 'City View', 'Room with city view', 2, 13500)
    INTO ROOM_TYPES VALUES (12, 'Premium King', 'Premium king bedroom', 2, 17000)
    INTO ROOM_TYPES VALUES (13, 'Connecting Room', 'Connecting family rooms', 4, 20000)
    INTO ROOM_TYPES VALUES (14, 'Accessible Room', 'Accessible guest room', 2, 9000)
    INTO ROOM_TYPES VALUES (15, 'Luxury Suite', 'High-end luxury suite', 3, 28000)
SELECT 1 FROM DUAL;


-- --------------------------------------------------
-- 3. INSERT DATA INTO DEPARTMENTS
-- --------------------------------------------------

-- Departments organize hotel employees.
-- EMPLOYEES will later use department_id as a FOREIGN KEY.

INSERT ALL
    INTO DEPARTMENTS VALUES (1, 'Front Office', 'Reception and guest check-in')
    INTO DEPARTMENTS VALUES (2, 'Housekeeping', 'Room cleaning and maintenance')
    INTO DEPARTMENTS VALUES (3, 'Food and Beverage', 'Food and restaurant services')
    INTO DEPARTMENTS VALUES (4, 'Human Resources', 'Employee management')
    INTO DEPARTMENTS VALUES (5, 'Finance', 'Accounts and financial operations')
    INTO DEPARTMENTS VALUES (6, 'Security', 'Hotel safety and security')
    INTO DEPARTMENTS VALUES (7, 'Maintenance', 'Building and equipment repairs')
    INTO DEPARTMENTS VALUES (8, 'Marketing', 'Promotions and advertising')
    INTO DEPARTMENTS VALUES (9, 'IT Support', 'Technical and computer support')
    INTO DEPARTMENTS VALUES (10, 'Sales', 'Corporate and group bookings')
    INTO DEPARTMENTS VALUES (11, 'Kitchen', 'Food preparation')
    INTO DEPARTMENTS VALUES (12, 'Laundry', 'Laundry and linen services')
    INTO DEPARTMENTS VALUES (13, 'Customer Relations', 'Guest satisfaction')
    INTO DEPARTMENTS VALUES (14, 'Procurement', 'Purchasing hotel supplies')
    INTO DEPARTMENTS VALUES (15, 'Administration', 'General hotel administration')
SELECT 1 FROM DUAL;


-- --------------------------------------------------
-- 4. INSERT DATA INTO HOTEL_SERVICES
-- --------------------------------------------------

-- These are the additional services offered by the hotel.
-- SERVICE_REQUESTS will later refer to service_id.

INSERT ALL
    INTO HOTEL_SERVICES VALUES (1, 'Room Service', 1500, 'Food delivered to guest room')
    INTO HOTEL_SERVICES VALUES (2, 'Laundry', 1000, 'Clothes washing and ironing')
    INTO HOTEL_SERVICES VALUES (3, 'Airport Pickup', 3000, 'Airport transportation')
    INTO HOTEL_SERVICES VALUES (4, 'Airport Dropoff', 3000, 'Transportation to airport')
    INTO HOTEL_SERVICES VALUES (5, 'Spa', 4000, 'Spa and relaxation service')
    INTO HOTEL_SERVICES VALUES (6, 'Gym Access', 1000, 'Access to fitness facilities')
    INTO HOTEL_SERVICES VALUES (7, 'Breakfast', 1200, 'Breakfast meal service')
    INTO HOTEL_SERVICES VALUES (8, 'Lunch', 1800, 'Lunch meal service')
    INTO HOTEL_SERVICES VALUES (9, 'Dinner', 2200, 'Dinner meal service')
    INTO HOTEL_SERVICES VALUES (10, 'Car Rental', 5000, 'Vehicle rental service')
    INTO HOTEL_SERVICES VALUES (11, 'Conference Hall', 10000, 'Meeting and conference facility')
    INTO HOTEL_SERVICES VALUES (12, 'WiFi Premium', 500, 'Premium internet access')
    INTO HOTEL_SERVICES VALUES (13, 'Extra Bed', 2000, 'Additional guest bed')
    INTO HOTEL_SERVICES VALUES (14, 'City Tour', 6000, 'Guided city sightseeing')
    INTO HOTEL_SERVICES VALUES (15, 'Babysitting', 2500, 'Childcare service')
SELECT 1 FROM DUAL;


-- --------------------------------------------------
-- 5. SAVE ALL INSERTED RECORDS
-- --------------------------------------------------

-- COMMIT permanently saves the inserted records.

COMMIT;


-- ==================================================
-- END OF MASTER DATA INSERTION
-- ==================================================




-- Check number of guests
SELECT COUNT(*) AS TOTAL_GUESTS
FROM GUESTS;

-- Check number of room types
SELECT COUNT(*) AS TOTAL_ROOM_TYPES
FROM ROOM_TYPES;

-- Check number of departments
SELECT COUNT(*) AS TOTAL_DEPARTMENTS
FROM DEPARTMENTS;

-- Check number of hotel services
SELECT COUNT(*) AS TOTAL_SERVICES
FROM HOTEL_SERVICES;

