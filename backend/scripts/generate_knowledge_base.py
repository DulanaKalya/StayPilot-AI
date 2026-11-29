from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[2]

KNOWLEDGE_BASE_DIR = ROOT_DIR / "data" / "knowledge_base"


DOCUMENTS = {

    "hotel_overview.md": """
# Azure Bay Resort — Hotel Overview

## About the Hotel

Azure Bay Resort is a fictional beachside resort located
in Negombo, Sri Lanka.

The resort offers accommodation for business travelers,
couples, families and international tourists.

## Accommodation

The hotel has 100 rooms across five categories:

- Standard
- Deluxe
- Ocean View
- Family Suite
- Presidential Suite

Current room prices, capacities and availability must
be retrieved from the hotel reservation system.

## Reception

The reception desk operates 24 hours a day.

Guests can receive assistance in English, Sinhala and Tamil.

## Guest Services

The hotel provides:

- Room service
- Housekeeping
- Airport transportation assistance
- Laundry assistance
- Maintenance support
- Local sightseeing assistance

All hotel times follow the Asia/Colombo timezone.

The hotel's operating currency is USD.
""",

    "hotel_policies.md": """
# Azure Bay Resort — Hotel Policies

## Check-in and Checkout

Standard check-in time is 2:00 PM.

Standard checkout time is 11:00 AM.

Early check-in and late checkout are subject to
availability and reception approval.

## Identification Policy

Guests must provide a valid government-issued
identification document or passport at check-in.

## Reservation Policy

Room reservations are subject to availability.

Guests must confirm their reservation details and total
price before a booking is created.

A confirmed reservation receives a unique booking reference.

## Cancellation Policy

Confirmed reservations can be cancelled through the hotel
reservation system.

Checked-in and checked-out reservations cannot be cancelled
through the automated assistant.

For this demonstration, no cancellation fees are charged.

## Smoking Policy

Smoking is prohibited inside guest rooms.

Guests may smoke only in designated outdoor areas.

## Pet Policy

Pets are not permitted in guest rooms.

Guests requiring assistance animals should contact reception
to discuss suitable arrangements.

## Children and Families

Children are welcome at Azure Bay Resort.

The total number of guests must not exceed the maximum
capacity of the selected room category.

## Payment Policy

Room prices are quoted in USD.

The current demonstration system does not process
real payments or collect credit card information.
""",

    "facilities.md": """
# Azure Bay Resort — Facilities

## Swimming Pool

The outdoor swimming pool is open daily from
7:00 AM to 8:00 PM.

Pool towels are available upon request.

Children must be supervised by a responsible adult.

## Fitness Center

The fitness center operates daily from
6:00 AM to 10:00 PM.

Facilities include treadmills, exercise bicycles,
free weights and basic strength training equipment.

## Spa and Wellness

The spa operates daily from 9:00 AM to 7:00 PM.

Available treatments include:

- Traditional Ayurvedic-inspired massage
- Aromatherapy massage
- Foot massage
- Relaxation treatments

Advance arrangements through reception are recommended.
Treatment prices must be confirmed with reception.

## Wi-Fi

Complimentary Wi-Fi is available in guest rooms
and public hotel areas.

Guests experiencing connection problems can submit
a maintenance request.

## Housekeeping

Regular housekeeping is available between
8:00 AM and 5:00 PM.

Additional cleaning, towels, pillows and toiletries
can be requested through guest services.

## Parking

Complimentary parking is available for hotel guests,
subject to available spaces.

## Laundry

Laundry assistance is available through reception.

Laundry prices and collection times must be confirmed
with hotel staff.

## Beach Access

Guests can access the beach from the resort area.

Swimming in the sea is subject to weather conditions
and local safety guidance.
""",

    "restaurant_menu.md": """
# Azure Bay Resort — Restaurant and Room Service

## Restaurant Opening Hours

Breakfast: 6:30 AM to 10:00 AM.

Lunch: 12:00 PM to 3:00 PM.

Dinner: 6:30 PM to 10:00 PM.

Room service: 6:00 AM to 11:00 PM.

## Sri Lankan Breakfast

Available breakfast options include:

- String hoppers with dhal curry and coconut sambol
- Plain hoppers and egg hoppers
- Kiribath with lunu miris
- Coconut roti
- Pittu with coconut milk and curry
- Seasonal tropical fruits
- Ceylon tea

## Sri Lankan Main Courses

Available dishes include:

- Traditional Sri Lankan rice and curry
- Chicken kottu
- Vegetable kottu
- Seafood fried rice
- Fish ambul thiyal
- Chicken curry
- Dhal curry
- Pol sambol

## International Menu

International options include:

- Club sandwiches
- Pasta
- Grilled chicken
- Vegetable salads
- French fries

## Beverages

Available beverages include:

- Ceylon black tea
- Milk tea
- Coffee
- Fresh king coconut water
- Mango juice
- Papaya juice
- Lime juice

## Desserts

Available desserts include:

- Watalappan
- Curd and treacle
- Fresh fruit platters
- Ice cream

## Dietary Requirements

Vegetarian meals are available.

Guests with food allergies, vegan requirements or
other dietary restrictions should inform restaurant staff.

The assistant must not guarantee that a meal is
allergen-free without confirmation from restaurant staff.

## Food Ordering

Checked-in guests with an active reservation can submit
room service requests through StayPilot AI.

A submitted request does not guarantee that the food
has been prepared or delivered.

Current food prices and item availability must be
confirmed with restaurant staff.
""",

    "transportation.md": """
# Azure Bay Resort — Transportation

## Airport Transfers

The hotel assists guests with arranging transportation
to and from Bandaranaike International Airport (BIA).

Guests should provide:

- Pickup or drop-off location
- Preferred date and time
- Number of passengers
- Flight number, if relevant
- Luggage requirements

Transportation prices depend on the vehicle and journey.

Final prices and availability must be confirmed by
hotel staff.

## Local Transportation

The hotel can assist with arranging:

- Tuk-tuks
- Private taxis
- Cars
- Passenger vans

Common requested destinations include:

- Negombo town
- Colombo Fort
- Bandaranaike International Airport
- Negombo Beach
- Muthurajawela

## Sightseeing Transportation

Guests can request assistance with arranging
transportation for sightseeing trips.

Route details, travel times and prices must be confirmed
with the transport provider.

## Transportation Requests

Guests with an active hotel stay can submit transportation
requests through the guest services system.

Guests who have not checked in should contact reception
for pre-arrival airport transportation arrangements.

Creating a transportation request does not mean that
a vehicle has been booked or dispatched.

Hotel staff must confirm the arrangement.
""",

    "local_attractions.md": """
# Azure Bay Resort — Local Sightseeing Guide

## Negombo Sightseeing

The following destinations are suggested topics for
guests interested in exploring the Negombo area.

## Negombo Beach

Suggested activities:

- Beach walks
- Sunset viewing
- Photography
- Relaxation

Guests should follow local safety guidance.

## Negombo Fish Market

Suggested activity:

- Explore the local fishing and seafood culture.

Confirm visiting arrangements and opening hours locally.

## Negombo Dutch Canal

Suggested activity:

- Explore the canal area and its surroundings.

Ask reception about available sightseeing arrangements.

## St. Mary's Church

Suggested activity:

- Cultural and architectural sightseeing.

Visitors should respect religious customs and
confirm visiting hours.

## Muthurajawela Wetlands

Suggested activities:

- Nature sightseeing
- Birdwatching
- Guided boat tour inquiries

Tour schedules and availability must be confirmed
with local operators.

## Colombo Day Trips

Guests interested in visiting Colombo may ask about:

- Galle Face Green
- Colombo National Museum
- Gangaramaya Temple
- Colombo Fort
- Independence Square

## Sightseeing Information Policy

This guide provides general sightseeing suggestions.

Opening hours, admission prices, weather conditions,
travel times and tour availability are not maintained
as live information.

Guests should confirm current arrangements with
reception or the relevant service provider.
""",

    "faq.md": """
# Azure Bay Resort — Frequently Asked Questions

## Can I check room availability online?

Yes. StayPilot AI can check the hotel's reservation
database for available rooms.

Guests should provide check-in date, checkout date
and number of guests.

## How do I retrieve my booking?

Guests can retrieve their own reservations using
their authenticated account and booking reference.

## Can I cancel a reservation?

Confirmed reservations can be cancelled after the
guest explicitly confirms the cancellation request.

## Can I request extra towels?

Yes. Guests with an active hotel stay can submit an
amenities request for additional towels or toiletries.

## Can I order Sri Lankan food?

Yes. Sri Lankan dishes are available through the
restaurant and room service.

See the restaurant menu for available meal categories.

## Is Wi-Fi available?

Complimentary Wi-Fi is available in guest rooms
and public areas.

## Can I request airport transportation?

Yes. Checked-in guests can submit a transportation
request. Pre-arrival arrangements require reception
assistance.

## How do I check my service request status?

StayPilot AI can retrieve service request statuses
from the hotel database.

Supported statuses include:

- Pending
- In progress
- Completed
- Cancelled

## Does submitting a service request mean it is completed?

No. A newly submitted service request is pending until
hotel staff process it.

## Can StayPilot AI process payments?

No. The current demonstration does not process
payments or collect credit card information.

## How can I contact hotel staff?

Guests can contact the hotel's 24-hour reception
for assistance.
"""
}


def main():

    KNOWLEDGE_BASE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for filename, content in DOCUMENTS.items():

        file_path = KNOWLEDGE_BASE_DIR / filename

        if file_path.exists():

            print(f"[SKIP] {filename} already exists")

            continue

        file_path.write_text(
            content.strip() + "\n",
            encoding="utf-8"
        )

        print(f"[CREATED] {filename}")

    print("\nKnowledge base ready!")

    print(f"Location: {KNOWLEDGE_BASE_DIR}")

    print(
        "Total documents:",
        len(list(KNOWLEDGE_BASE_DIR.glob("*.md")))
    )


if __name__ == "__main__":
    main()
