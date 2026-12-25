// ============================================
// GRAND HORIZON HOTEL
// FILE: crud_operations.js
// PURPOSE: CRUD Operations Demonstration
// ============================================

use("GrandHorizonHotel");


// ============================================
// 1. GUEST CRUD OPERATIONS
// ============================================

print("\n========== GUEST CRUD ==========");

// CREATE
db.guests.insertOne({
    guestId: NumberInt(999),
    firstName: "Test",
    lastName: "Guest",
    email: "test.guest@example.com",
    phone: "03000000000",
    nationalId: "TEST-999",
    city: "Islamabad"
});

print("Guest Created");

// READ
print("\nGuest Read:");
printjson(db.guests.findOne({ guestId: 999 }));

// UPDATE
db.guests.updateOne(
    { guestId: 999 },
    { $set: { city: "Lahore" } }
);

print("\nGuest Updated:");
printjson(db.guests.findOne({ guestId: 999 }));

// DELETE
db.guests.deleteOne({ guestId: 999 });

print("Guest Deleted");


// ============================================
// 2. RESERVATION CRUD OPERATIONS
// ============================================

print("\n========== RESERVATION CRUD ==========");

// CREATE
db.reservations.insertOne({
    reservationId: NumberInt(9999),
    guestId: NumberInt(101),
    bookingDate: new Date("2026-12-25"),
    checkInDate: new Date("2026-12-26"),
    checkOutDate: new Date("2026-12-28"),
    reservationStatus: "PENDING",
    numberOfGuests: NumberInt(1),
    roomAssignments: [
        {
            roomId: NumberInt(201),
            nightlyRate: NumberInt(5000)
        }
    ]
});

print("Reservation Created");

// READ
print("\nReservation Read:");
printjson(db.reservations.findOne({ reservationId: 9999 }));

// UPDATE
db.reservations.updateOne(
    { reservationId: 9999 },
    { $set: { reservationStatus: "CONFIRMED" } }
);

print("\nReservation Updated:");
printjson(db.reservations.findOne({ reservationId: 9999 }));

// DELETE
db.reservations.deleteOne({ reservationId: 9999 });

print("Reservation Deleted");


// ============================================
// 3. ROOM CRUD OPERATIONS
// ============================================

print("\n========== ROOM CRUD ==========");

// CREATE
db.rooms.insertOne({
    roomId: NumberInt(9999),
    roomNumber: NumberInt(999),
    roomTypeId: NumberInt(1),
    floorNumber: NumberInt(9),
    roomStatus: "AVAILABLE"
});

print("Room Created");

// READ
print("\nRoom Read:");
printjson(db.rooms.findOne({ roomId: 9999 }));

// UPDATE
db.rooms.updateOne(
    { roomId: 9999 },
    { $set: { roomStatus: "OCCUPIED" } }
);

print("\nRoom Updated:");
printjson(db.rooms.findOne({ roomId: 9999 }));

// DELETE
db.rooms.deleteOne({ roomId: 9999 });

print("Room Deleted");


// ============================================
// 4. SERVICE REQUEST CRUD OPERATIONS
// ============================================

print("\n========== SERVICE REQUEST CRUD ==========");

// CREATE
db.serviceRequests.insertOne({
    requestId: NumberInt(9999),
    guestId: NumberInt(101),
    serviceId: NumberInt(1),
    requestDate: new Date("2026-12-25"),
    requestStatus: "PENDING"
});

print("Service Request Created");

// READ
print("\nService Request Read:");
printjson(db.serviceRequests.findOne({ requestId: 9999 }));

// UPDATE
db.serviceRequests.updateOne(
    { requestId: 9999 },
    { $set: { requestStatus: "COMPLETED" } }
);

print("\nService Request Updated:");
printjson(db.serviceRequests.findOne({ requestId: 9999 }));

// DELETE
db.serviceRequests.deleteOne({ requestId: 9999 });

print("Service Request Deleted");


// ============================================
// FINAL VERIFICATION
// ============================================

print("\n========== FINAL VERIFICATION ==========");

print("Test Guest:",
    db.guests.countDocuments({ guestId: 999 }));

print("Test Reservation:",
    db.reservations.countDocuments({ reservationId: 9999 }));

print("Test Room:",
    db.rooms.countDocuments({ roomId: 9999 }));

print("Test Service Request:",
    db.serviceRequests.countDocuments({ requestId: 9999 }));

print("\nALL CRUD OPERATIONS COMPLETED");