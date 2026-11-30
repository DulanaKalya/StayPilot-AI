import { apiClient } from "@/api/client"

import type {
    ChatRequest,
    ChatResponse,
    ConfirmationRequest
} from "../types/chat.types"


export async function sendChatMessage(
    payload: ChatRequest
): Promise<ChatResponse> {

    const { data } =
        await apiClient.post<ChatResponse>(
            "/chat",
            payload
        )

    return data
}


export async function confirmChatAction(
    payload: ConfirmationRequest
): Promise<ChatResponse> {

    const { data } =
        await apiClient.post<ChatResponse>(
            "/chat/confirm",
            payload
        )

    return data
}

