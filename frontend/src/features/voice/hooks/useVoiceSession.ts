import {
    useEffect,
    useRef,
    useState
} from "react"

import {
    createVoiceSession
} from "../api/voiceApi"

import {
    getApiErrorMessage
} from "@/api/errors"

import type {
    VoiceSessionResponse
} from "../types/voice.types"


export function useVoiceSession() {

    const [session, setSession] =
        useState<VoiceSessionResponse | null>(null)

    const [isStarting, setIsStarting] =
        useState(false)

    const [error, setError] =
        useState<string | null>(null)

    const requestId = useRef(0)

    const requestLock = useRef(false)


    useEffect(() => {

        return () => {

            // Invalidate any in-flight request so a token that
            // arrives after the page unmounts is ignored.
            requestId.current += 1

            requestLock.current = false
        }

    }, [])


    async function startSession() {

        if (requestLock.current || session) {
            return
        }

        requestLock.current = true

        const currentRequest = ++requestId.current

        setIsStarting(true)

        setError(null)

        try {

            const result = await createVoiceSession()

            if (
                currentRequest !== requestId.current
            ) {
                return
            }

            setSession(result)

        } catch (error) {

            if (
                currentRequest === requestId.current
            ) {

                setError(
                    getApiErrorMessage(error)
                )
            }

        } finally {

            if (
                currentRequest === requestId.current
            ) {

                setIsStarting(false)

                requestLock.current = false
            }
        }
    }


    function endSession() {

        requestId.current += 1

        requestLock.current = false

        setSession(null)

        setIsStarting(false)
    }


    function failSession(message: string) {

        endSession()

        setError(message)
    }


    return {

        session,

        isStarting,

        error,

        startSession,

        endSession,

        failSession
    }
}


export type VoiceSessionController =
    ReturnType<typeof useVoiceSession>
