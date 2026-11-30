import { apiClient } from "@/api/client"

import type {
    ServiceHistoryResponse
} from "../types/service.types"


export async function getServiceRequests():
    Promise<ServiceHistoryResponse> {

    const { data } =
        await apiClient.get<ServiceHistoryResponse>(
            "/service-requests"
        )

    if (!Array.isArray(data?.requests)) {

        throw new Error(
            "Invalid service request history response."
        )
    }

    return data
}
