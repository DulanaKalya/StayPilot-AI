import { apiClient } from "@/api/client"

import type {
    ReservationHistoryResponse
} from "../types/reservation.types"


export async function getReservations():
    Promise<ReservationHistoryResponse> {

    const { data } =
        await apiClient.get<ReservationHistoryResponse>(
            "/reservations"
        )

    if (!Array.isArray(data?.reservations)) {

        throw new Error(
            "Invalid reservation history response."
        )
    }

    return data
}
