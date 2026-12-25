# Grand Horizon Hotel

## SQL and MongoDB Query Comparison

### 1. Guest Search by City

**SQL:**

```sql
SELECT *
FROM GUESTS
WHERE CITY = 'Islamabad';
```

**MongoDB:**

```javascript
db.guests.find({
  city: "Islamabad",
});
```

### 2. Reservations with Guest Details

**SQL:**

```sql
SELECT
    R.RESERVATION_ID,
    G.FIRST_NAME,
    G.LAST_NAME,
    R.RESERVATION_STATUS
FROM RESERVATIONS R
JOIN GUESTS G
ON R.GUEST_ID = G.GUEST_ID;
```

**MongoDB:**

```javascript
db.reservations.aggregate([
  {
    $lookup: {
      from: "guests",
      localField: "guestId",
      foreignField: "guestId",
      as: "guestDetails",
    },
  },
  {
    $unwind: "$guestDetails",
  },
]);
```

### 3. Payment Summary

**SQL:**

```sql
SELECT
    PAYMENT_METHOD,
    COUNT(*) AS TOTAL_PAYMENTS,
    SUM(AMOUNT) AS TOTAL_AMOUNT
FROM PAYMENTS
GROUP BY PAYMENT_METHOD;
```

**MongoDB:**

```javascript
db.payments.aggregate([
  {
    $group: {
      _id: "$paymentMethod",
      totalPayments: { $sum: 1 },
      totalAmount: { $sum: "$amount" },
    },
  },
]);
```

## Conclusion

SQL uses relational tables, joins and structured queries.

MongoDB uses document-based storage, collection queries
and aggregation pipelines.

Both databases can manage hotel information, but they
organize and retrieve data differently.
