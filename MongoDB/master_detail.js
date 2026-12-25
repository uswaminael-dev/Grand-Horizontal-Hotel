// ============================================
// GRAND HORIZON HOTEL
// FILE: master_detail.js
// PURPOSE: Master-Detail Workflow
// ============================================

use("GrandHorizonHotel");

print("\n========== MASTER-DETAIL WORKFLOW ==========");

db.reservations
  .aggregate([
    {
      $match: {
        reservationId: 1001,
      },
    },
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
    {
      $project: {
        _id: 0,
        reservationId: 1,
        reservationStatus: 1,
        bookingDate: 1,
        checkInDate: 1,
        checkOutDate: 1,
        numberOfGuests: 1,

        guestDetails: {
          guestId: "$guestDetails.guestId",
          firstName: "$guestDetails.firstName",
          lastName: "$guestDetails.lastName",
          email: "$guestDetails.email",
          city: "$guestDetails.city",
        },

        roomAssignments: 1,
      },
    },
  ])
  .forEach(printjson);

print("\nMASTER-DETAIL WORKFLOW COMPLETED");
