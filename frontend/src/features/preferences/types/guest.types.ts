export interface GuestProfile {

    guest_id: string

    full_name: string

    email: string

    phone: string | null

    created_at: string
}


export interface GuestPreferencesResponse {

    guest_id: string

    preferences: Record<string, string>
}
