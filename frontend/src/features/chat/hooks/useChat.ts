import { useRef, useState } from "react"

import {
    useMutation,
    useQueryClient
} from "@tanstack/react-query"

import {
    sendChatMessage,
    confirmChatAction
} from "../api/chatApi"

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

        isConfirming: false,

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

    const queryClient = useQueryClient()

    const confirmationMutation = useMutation({

        mutationFn: confirmChatAction,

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

            // A plain chat message can change long-term
            // preferences, e.g. "I prefer vegetarian meals."
            void queryClient.invalidateQueries({
                queryKey: ["preferences"]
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


    async function confirmAction(

        actionId: string,

        approved: boolean

    ): Promise<void> {

        const current = sessionRef.current

        const pending = current.pendingConfirmation

        if (
            requestLock.current ||
            current.isBlocked ||
            !current.threadId ||
            !pending ||
            pending.action_id !== actionId ||
            typeof approved !== "boolean"
        ) {
            return
        }

        requestLock.current = true

        const decisionMessage = createMessage(
            "user",
            approved
                ? "I approve this action."
                : "I reject this action."
        )

        updateSession({

            messages: [
                ...current.messages,
                decisionMessage
            ],

            isConfirming: true,

            error: null
        })

        try {

            const result =
                await confirmationMutation.mutateAsync({

                    thread_id: current.threadId,

                    action_id: pending.action_id,

                    approved
                })

            validateResponse(
                result,
                current.threadId
            )

            if (
                result.status !== "completed" ||
                result.confirmation != null
            ) {

                throw new Error(
                    "Unexpected confirmation response."
                )
            }

            const assistantMessage = createMessage(

                "assistant",

                result.response
            )

            updateSession({

                messages: [
                    ...sessionRef.current.messages,
                    assistantMessage
                ],

                pendingConfirmation: null,

                threadId: result.thread_id
            })

            // Refresh relevant server-state caches.
            // These keys will be used by our future dashboards.

            void queryClient.invalidateQueries({
                queryKey: ["reservations"]
            })

            void queryClient.invalidateQueries({
                queryKey: ["guest-services"]
            })

            void queryClient.invalidateQueries({
                queryKey: ["preferences"]
            })

        } catch (error) {

            updateSession({

                error: getApiErrorMessage(error),

                isBlocked: true
            })

        } finally {

            updateSession({

                isConfirming: false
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

        confirmationMutation.reset()
    }


    return {

        ...session,

        sendMessage,

        confirmAction,

        newChat,

        canSend:
            !session.isSending &&
            !session.isConfirming &&
            !session.isBlocked &&
            !session.pendingConfirmation,

        canConfirm:
            !session.isSending &&
            !session.isConfirming &&
            !session.isBlocked &&
            !!session.pendingConfirmation &&
            !!session.threadId
    }
}


export type ChatController =
    ReturnType<typeof useChat>
