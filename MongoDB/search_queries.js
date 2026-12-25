// ============================================
// GRAND HORIZON HOTEL
// FILE: search_queries.js
// PURPOSE: Searchable Workflows
// ============================================

use("GrandHorizonHotel");

// ============================================
// SEARCH SCREEN 1: GUEST SEARCH
// ============================================

print("\n========== GUEST SEARCH SCREEN ==========");

// Search guests by city
print("\n1. Search Guests by City: Islamabad");

db.guests
  .find(
    { city: "Islamabad" },
    {
      _id: 0,
      guestId: 1,
      firstName: 1,
      lastName: 1,
      email: 1,
      city: 1,
    },
  )
  .forEach(printjson);

// Search guest by ID
print("\n2. Search Guest by ID: 101");

printjson(db.guests.findOne({ guestId: 101 }, { _id: 0 }));

// ============================================
// SEARCH SCREEN 2: RESERVATION SEARCH
// ============================================

print("\n========== RESERVATION SEARCH SCREEN ==========");

// Search reservation by ID
print("\n1. Search Reservation ID: 1001");

db.reservations.find({ reservationId: 1001 }).forEach(printjson);

// Search reservations by status
print("\n2. Search Reservations: CONFIRMED");

db.reservations
  .find(
    { reservationStatus: "CONFIRMED" },
    {
      _id: 0,
      reservationId: 1,
      guestId: 1,
      reservationStatus: 1,
      checkInDate: 1,
      checkOutDate: 1,
    },
  )
  .forEach(printjson);

print("\nALL SEARCH WORKFLOWS COMPLETED");
