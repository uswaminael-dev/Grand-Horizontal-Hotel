// ============================================
// GRAND HORIZON HOTEL
// FILE: reports.js
// PURPOSE: Aggregation Reports
// ============================================

use("GrandHorizonHotel");

// ============================================
// REPORT 1: GUEST RESERVATION REPORT
// ============================================

print("\n========== REPORT 1: GUEST RESERVATION ==========");

db.guests
  .aggregate([
    {
      $lookup: {
        from: "reservations",
        localField: "guestId",
        foreignField: "guestId",
        as: "reservations",
      },
    },
    {
      $project: {
        _id: 0,
        guestId: 1,
        firstName: 1,
        lastName: 1,
        city: 1,

        totalReservations: {
          $size: "$reservations",
        },

        reservations: {
          $map: {
            input: "$reservations",
            as: "r",
            in: {
              reservationId: "$$r.reservationId",
              status: "$$r.reservationStatus",
            },
          },
        },
      },
    },
    {
      $sort: { guestId: 1 },
    },
  ])
  .forEach(printjson);

// ============================================
// REPORT 2: PAYMENT SUMMARY REPORT
// ============================================

print("\n========== REPORT 2: PAYMENT SUMMARY ==========");

db.payments
  .aggregate([
    {
      $facet: {
        paymentMethodSummary: [
          {
            $group: {
              _id: "$paymentMethod",
              totalPayments: { $sum: 1 },
              totalAmount: { $sum: "$amount" },
              averageAmount: { $avg: "$amount" },
            },
          },
          {
            $sort: { _id: 1 },
          },
        ],

        grandTotal: [
          {
            $group: {
              _id: null,
              totalTransactions: { $sum: 1 },
              totalPaymentAmount: { $sum: "$amount" },
            },
          },
          {
            $project: { _id: 0 },
          },
        ],
      },
    },
  ])
  .forEach(printjson);

// ============================================
// REPORT 3: ROOM BOOKING REPORT
// ============================================

print("\n========== REPORT 3: ROOM BOOKING ==========");

db.reservations
  .aggregate([
    {
      $unwind: "$roomAssignments",
    },
    {
      $group: {
        _id: "$roomAssignments.roomId",

        totalBookings: {
          $sum: 1,
        },

        totalAssignedNightlyRate: {
          $sum: "$roomAssignments.nightlyRate",
        },

        averageNightlyRate: {
          $avg: "$roomAssignments.nightlyRate",
        },
      },
    },
    {
      $lookup: {
        from: "rooms",
        localField: "_id",
        foreignField: "roomId",
        as: "roomDetails",
      },
    },
    {
      $unwind: "$roomDetails",
    },
    {
      $project: {
        _id: 0,
        roomId: "$_id",
        roomNumber: "$roomDetails.roomNumber",
        totalBookings: 1,
        totalAssignedNightlyRate: 1,
        averageNightlyRate: 1,
      },
    },
    {
      $sort: { roomNumber: 1 },
    },
  ])
  .forEach(printjson);

print("\n========== ALL 3 REPORTS COMPLETED ==========");
