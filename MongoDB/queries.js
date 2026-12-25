use("GrandHorizonHotel");

print("\n===== GRAND HORIZON HOTEL =====");
print("===== MONGODB QUERIES =====");

// Query 1: Display all guests
print("\nQUERY 1: All Guests");
printjson(db.guests.find().toArray());

// Query 2: Search guests by city
print("\nQUERY 2: Guests from Islamabad");
printjson(
  db.guests
    .find({
      city: "Islamabad",
    })
    .toArray(),
);

// Query 3: Completed reservations
print("\nQUERY 3: Completed Reservations");
printjson(
  db.reservations
    .find({
      reservationStatus: "COMPLETED",
    })
    .toArray(),
);

// Query 4: Selected reservation details
print("\nQUERY 4: Reservation Details");
printjson(
  db.reservations
    .find(
      {},
      {
        _id: 0,
        reservationId: 1,
        guestId: 1,
        checkInDate: 1,
        checkOutDate: 1,
        reservationStatus: 1,
      },
    )
    .toArray(),
);

// Query 5: Sort guests alphabetically
print("\nQUERY 5: Guests Sorted by First Name");
printjson(
  db.guests
    .find()
    .sort({
      firstName: 1,
    })
    .toArray(),
);

// Query 6: Reservations with more than 2 guests
print("\nQUERY 6: Reservations with More Than 2 Guests");
printjson(
  db.reservations
    .find({
      numberOfGuests: { $gt: 2 },
    })
    .toArray(),
);

// Query 7: Available rooms
print("\nQUERY 7: Available Rooms");
printjson(
  db.rooms
    .find({
      roomStatus: "AVAILABLE",
    })
    .toArray(),
);

// Query 8: Completed payments
print("\nQUERY 8: Completed Payments");
printjson(
  db.payments
    .find({
      paymentStatus: "COMPLETED",
    })
    .toArray(),
);

// Query 9: Update guest city (demonstration only)
// Intentionally commented to preserve original data.

// Query 10: Total reservations
print("\nQUERY 10: Total Reservations");
print("Total: " + db.reservations.countDocuments());

print("\n===== ALL QUERIES EXECUTED =====");
