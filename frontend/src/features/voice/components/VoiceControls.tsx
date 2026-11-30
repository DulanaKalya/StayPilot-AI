import { useRef, useState } from "react"

import {
    Mic,
    MicOff,
    Volume2,
    VolumeX,
    PhoneOff
} from "lucide-react"

import {
    useLocalParticipant,
    useConnectionState
} from "@livekit/components-react"

import {
    ConnectionState
} from "livekit-client"

import { Button } from "@/components/ui/button"


interface VoiceControlsProps {

    speakerMuted: boolean

    onToggleSpeaker: () => void

    onEnd: () => void
}


export function VoiceControls({

    speakerMuted,

    onToggleSpeaker,

    onEnd

}: VoiceControlsProps) {

    const {

        localParticipant,

        isMicrophoneEnabled,

        lastMicrophoneError

    } = useLocalParticipant()

    const connectionState =
        useConnectionState()

    const [isUpdating, setIsUpdating] =
        useState(false)

    const [error, setError] =
        useState<string | null>(null)

    const microphoneLock = useRef(false)


    async function toggleMicrophone() {

        if (
            microphoneLock.current ||
            connectionState !== ConnectionState.Connected
        ) {
            return
        }

        microphoneLock.current = true

        setIsUpdating(true)

        setError(null)

        try {

            await localParticipant.setMicrophoneEnabled(

                !localParticipant.isMicrophoneEnabled

            )

        } catch {

            setError(
                "Unable to access the microphone. " +
                "Check your browser and device permissions."
            )

        } finally {

            setIsUpdating(false)

            microphoneLock.current = false
        }
    }


    return (

        <div className="space-y-4">

            <div className="flex flex-wrap items-start justify-center gap-6">

                {/* Microphone */}

                <div className="flex flex-col items-center gap-2">

                    <Button

                        size="icon"

                        variant={
                            isMicrophoneEnabled
                                ? "secondary"
                                : "outline"
                        }

                        className="h-14 w-14 rounded-full"

                        aria-label={
                            isMicrophoneEnabled
                                ? "Mute microphone"
                                : "Unmute microphone"
                        }

                        disabled={
                            isUpdating ||
                            connectionState !== ConnectionState.Connected
                        }

                        onClick={() => {

                            void toggleMicrophone()

                        }}
                    >

                        {isMicrophoneEnabled ? (

                            <Mic className="h-6 w-6" />

                        ) : (

                            <MicOff className="h-6 w-6" />

                        )}

                    </Button>

                    <span className="text-xs text-muted-foreground">

                        {isMicrophoneEnabled

                            ? "Mute"

                            : "Unmute"
                        }

                    </span>

                </div>

                {/* Speaker */}

                <div className="flex flex-col items-center gap-2">

                    <Button

                        size="icon"

                        variant="secondary"

                        className="h-14 w-14 rounded-full"

                        aria-label={
                            speakerMuted
                                ? "Enable speaker"
                                : "Mute speaker"
                        }

                        onClick={onToggleSpeaker}
                    >

                        {speakerMuted ? (

                            <VolumeX className="h-6 w-6" />

                        ) : (

                            <Volume2 className="h-6 w-6" />

                        )}

                    </Button>

                    <span className="text-xs text-muted-foreground">

                        {speakerMuted

                            ? "Enable sound"

                            : "Speaker"
                        }

                    </span>

                </div>

                {/* End conversation */}

                <div className="flex flex-col items-center gap-2">

                    <Button

                        variant="destructive"

                        size="icon"

                        className="h-14 w-14 rounded-full"

                        aria-label="End conversation"

                        onClick={onEnd}
                    >

                        <PhoneOff className="h-6 w-6" />

                    </Button>

                    <span className="text-xs text-muted-foreground">

                        End call

                    </span>

                </div>

            </div>

            {(error || lastMicrophoneError) && (

                <p
                    role="alert"
                    className="text-center text-sm text-destructive"
                >

                    {error ??
                        "Microphone unavailable. Check permissions and try unmuting."
                    }

                </p>

            )}

        </div>
    )
}
