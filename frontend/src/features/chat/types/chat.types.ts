export type ActionName =
    | "create_reservation"
    | "cancel_reservation"
    | "create_service_request"
    | "cancel_service_request"


export type ChatStatus =
    | "completed"
    | "awaiting_confirmation"


export interface ChatRequest {

    message: string

    thread_id?: string | null
}


export interface ConfirmationDetails {

    action_id: string

    action: ActionName

    summary: string
}


export interface ChatResponse {

    thread_id: string

    status: ChatStatus

    response: string

    confirmation: ConfirmationDetails | null

    llm_calls: number
}


export interface ConfirmationRequest {

    thread_id: string

    action_id: string

    approved: boolean
}

export interface Message {

    id: string

    role: "user" | "assistant"

    content: string

    createdAt: string
}

export interface ChatSession {

    messages: Message[]

    threadId: string | null

    pendingConfirmation: ConfirmationDetails | null

    isBlocked: boolean

    isSending: boolean

    isConfirming: boolean

    error: string | null
}
