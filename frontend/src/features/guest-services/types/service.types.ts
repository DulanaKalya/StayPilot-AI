export type ServiceStatus =
    | "pending"
    | "in_progress"
    | "completed"
    | "cancelled"


export interface ServiceRequest {

    request_id: string

    reservation_id: string

    service_type: string

    description: string

    status: ServiceStatus

    created_at: string

    updated_at: string
}


export interface ServiceHistoryResponse {

    guest_id: string

    total_requests: number

    requests: ServiceRequest[]
}
