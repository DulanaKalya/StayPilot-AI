import { useRef, useState } from "react"

import { useMutation } from "@tanstack/react-query"

import { sendChatMessage } from "../api/chatApi"

import { getApiErrorMessage } from "@/api/errors"

import type {
    Message,
    ChatSession,
    ChatResponse
} from "../types/chat.types"


function createMessage(
    role: Message["role"],
    content: string
): Message {

    return {
        id: crypto.randomUUID(),
        role,
        content,
        createdAt: new Date().toISOString()
    }
}


function createSession(): ChatSession {

    return {

        messages: [
            createMessage(
                "assistant",
                "Welcome to Azure Bay Resort! " +
                "I'm your personal AI concierge. " +
                "How may I assist you today?"
            )
        ],

        threadId: null,

        pendingConfirmation: null,

        isBlocked: false,

        isSending: false,

        error: null
    }
}


function validateResponse(
    result: ChatResponse,
    expectedThreadId: string | null
) {

    if (
        !result ||
        typeof result.thread_id !== "string" ||
        !result.thread_id ||
        typeof result.response !== "string"
    ) {
        throw new Error("Invalid backend response.")
    }

    if (
        expectedThreadId &&
        result.thread_id !== expectedThreadId
    ) {
        throw new Error("Unexpected thread ID.")
    }

    if (
        result.status !== "completed" &&
        result.status !== "awaiting_confirmation"
    ) {
        throw new Error("Invalid response status.")
    }

    if (result.status === "awaiting_confirmation") {

        if (
            !result.confirmation ||
            typeof result.confirmation.action_id !== "string" ||
            !result.confirmation.action_id ||
            typeof result.confirmation.summary !== "string" ||
            ![
                "create_reservation",
                "cancel_reservation",
                "create_service_request",
                "cancel_service_request"
            ].includes(result.confirmation.action)
        ) {
            throw new Error(
                "Missing or invalid confirmation details."
            )
        }

    } else if (result.confirmation != null) {

        throw new Error("Unexpected confirmation details.")
    }
}


export function useChat() {

    const [session, setSession] =
        useState<ChatSession>(createSession)

    const sessionRef = useRef(session)

    const requestLock = useRef(false)

    const mutation = useMutation({

        mutationFn: sendChatMessage,

        retry: false
    })


    function updateSession(
        changes: Partial<ChatSession>
    ) {

        const updated = {
            ...sessionRef.current,
            ...changes
        }

        sessionRef.current = updated

        setSession(updated)
    }


    async function sendMessage(
        content: string
    ): Promise<void> {

        const text = content.trim()

        const current = sessionRef.current

        if (
            !text ||
            text.length > 2000 ||
            requestLock.current ||
            current.isBlocked ||
            current.pendingConfirmation
        ) {
            return
        }

        requestLock.current = true

        const userMessage = createMessage(
            "user",
            text
        )

        updateSession({

            messages: [
                ...current.messages,
                userMessage
            ],

            isSending: true,

            error: null
        })

        try {

            const result = await mutation.mutateAsync({

                message: text,

                thread_id:
                    current.threadId ?? undefined
            })

            validateResponse(
                result,
                current.threadId
            )

            const assistantMessage = createMessage(
                "assistant",
                result.response
            )

            updateSession({

                messages: [
                    ...sessionRef.current.messages,
                    assistantMessage
                ],

                threadId: result.thread_id,

                pendingConfirmation:
                    result.status === "awaiting_confirmation"
                        ? result.confirmation
                        : null
            })

        } catch (error) {

            updateSession({

                error: getApiErrorMessage(error),

                isBlocked: true
            })

        } finally {

            updateSession({
                isSending: false
            })

            requestLock.current = false
        }
    }


    function newChat() {

        const current = sessionRef.current

        if (
            requestLock.current ||
            current.pendingConfirmation ||
            current.isBlocked
        ) {
            return
        }

        const nextSession = createSession()

        sessionRef.current = nextSession

        setSession(nextSession)

        mutation.reset()
    }


    return {

        ...session,

        sendMessage,

        newChat,

        canSend:
            !session.isSending &&
            !session.isBlocked &&
            !session.pendingConfirmation
    }
}


export type ChatController =
    ReturnType<typeof useChat>
