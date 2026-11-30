import { apiClient } from "@/api/client"

import type {
    GuestProfile,
    GuestPreferencesResponse
} from "../types/guest.types"


export async function getGuestProfile():
    Promise<GuestProfile> {

    const { data } =
        await apiClient.get<GuestProfile>(
            "/guests/me"
        )

    return data
}


export async function getGuestPreferences():
    Promise<GuestPreferencesResponse> {

    const { data } =
        await apiClient.get<GuestPreferencesResponse>(
            "/guests/me/preferences"
        )

    return data
}
