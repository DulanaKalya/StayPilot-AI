export type ReservationStatus =
    | "confirmed"
    | "checked_in"
    | "checked_out"
    | "cancelled"


export interface Reservation {

    reservation_id: string

    booking_reference: string

    room_id: string | number

    check_in: string

    check_out: string

    total_price: string | number

    currency: string

    status: ReservationStatus
}


export interface ReservationHistoryResponse {

    guest_id: string

    full_name: string

    total_reservations: number

    reservations: Reservation[]
}
