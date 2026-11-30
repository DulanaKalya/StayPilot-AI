import { apiClient } from "@/api/client"

import type {
    VoiceSessionResponse
} from "../types/voice.types"


export async function createVoiceSession():
    Promise<VoiceSessionResponse> {

    const { data } =
        await apiClient.post<VoiceSessionResponse>(
            "/voice/session"
        )

    if (
        !data ||
        typeof data.server_url !== "string" ||
        typeof data.participant_token !== "string" ||
        !data.participant_token ||
        typeof data.room_name !== "string" ||
        typeof data.participant_identity !== "string" ||
        typeof data.expires_in !== "number"
    ) {

        throw new Error(
            "Invalid voice session response."
        )
    }

    return data
}
