
-- =====================================================
-- GRAND HORIZON HOTEL
-- STEP 6: INSERT PAYMENT DATA
-- =====================================================

INSERT INTO PAYMENTS
(
    payment_id,
    reservation_id,
    payment_date,
    amount,
    payment_method,
    payment_status
)

SELECT
    4000 + R.RESERVATION_ID,

    R.RESERVATION_ID,

    R.BOOKING_DATE,

    -- Calculate room charges:
    -- Nightly room rate multiplied by number of nights.
    SUM(RR.NIGHTLY_RATE *
        (R.CHECK_OUT_DATE - R.CHECK_IN_DATE)),

    -- Select payment method based on reservation ID.
    -- MOD helps distribute payment methods.
    CASE
        WHEN MOD(R.RESERVATION_ID, 3) = 0
            THEN 'CASH'
        WHEN MOD(R.RESERVATION_ID, 3) = 1
            THEN 'CARD'
        ELSE 'BANK_TRANSFER'
    END,

    -- Assign payment status based on reservation status.
    CASE
        WHEN R.RESERVATION_STATUS = 'CANCELLED'
            THEN 'REFUNDED'

        WHEN R.RESERVATION_STATUS = 'PENDING'
            THEN 'PENDING'

        ELSE 'COMPLETED'
    END

FROM RESERVATIONS R

INNER JOIN RESERVATION_ROOMS RR
    ON R.RESERVATION_ID = RR.RESERVATION_ID

GROUP BY
    R.RESERVATION_ID,
    R.BOOKING_DATE,
    R.CHECK_IN_DATE,
    R.CHECK_OUT_DATE,
    R.RESERVATION_STATUS;


-- Save all payment records.

COMMIT;


-- =====================================================
-- END OF PAYMENT INSERTION
-- =====================================================


-- 1. Count total payments

SELECT COUNT(*) AS TOTAL_PAYMENTS
FROM PAYMENTS;


-- 2. Display all payment records

SELECT *
FROM PAYMENTS
ORDER BY PAYMENT_ID;


-- 3. Display reservation and payment details

SELECT
    R.RESERVATION_ID,
    G.FIRST_NAME,
    G.LAST_NAME,
    P.AMOUNT,
    P.PAYMENT_METHOD,
    P.PAYMENT_STATUS
FROM PAYMENTS P

INNER JOIN RESERVATIONS R
    ON P.RESERVATION_ID = R.RESERVATION_ID

INNER JOIN GUESTS G
    ON R.GUEST_ID = G.GUEST_ID

ORDER BY R.RESERVATION_ID;


-- 4. Calculate total completed payments

SELECT
    SUM(AMOUNT) AS TOTAL_REVENUE
FROM PAYMENTS
WHERE PAYMENT_STATUS = 'COMPLETED';


-- 5. Calculate payment totals by method

SELECT
    PAYMENT_METHOD,
    COUNT(*) AS TOTAL_TRANSACTIONS,
    SUM(AMOUNT) AS TOTAL_AMOUNT
FROM PAYMENTS
WHERE PAYMENT_STATUS = 'COMPLETED'
GROUP BY PAYMENT_METHOD
ORDER BY PAYMENT_METHOD;


-- 6. Count payments by status

SELECT
    PAYMENT_STATUS,
    COUNT(*) AS TOTAL_PAYMENTS
FROM PAYMENTS
GROUP BY PAYMENT_STATUS;

