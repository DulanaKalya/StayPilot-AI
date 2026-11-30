import {
    BarVisualizer,
    useVoiceAssistant,
    useConnectionState
} from "@livekit/components-react"

import {
    ConnectionState
} from "livekit-client"

import {
    AudioLines
} from "lucide-react"

import { cn } from "@/lib/utils"


const stateLabels: Record<string, string> = {

    disconnected: "Disconnected",

    connecting: "Connecting...",

    initializing: "Initializing assistant...",

    listening: "Listening...",

    thinking: "Thinking...",

    speaking: "Speaking..."
}


export function VoiceOrb() {

    const { state, audioTrack } =
        useVoiceAssistant()

    const connectionState =
        useConnectionState()

    const isConnected =
        connectionState === ConnectionState.Connected

    const isSpeaking =
        state === "speaking"

    const label = !isConnected

        ? connectionState === ConnectionState.Reconnecting
            ? "Reconnecting..."
            : "Connecting..."

        : stateLabels[state] ?? state


    return (

        <div className="flex flex-col items-center gap-5 py-6">

            <div className="relative flex h-64 w-64 items-center justify-center">

                <div
                    className={cn(
                        "absolute inset-0 rounded-full border border-primary/10 bg-primary/5",
                        isSpeaking && "animate-pulse"
                    )}
                />

                <div className="absolute inset-5 rounded-full border border-primary/15 bg-primary/5" />

                <div className="absolute inset-10 rounded-full border border-primary/20 bg-primary/10" />

                <div className="relative flex h-36 w-36 items-center justify-center rounded-full bg-primary text-primary-foreground shadow-xl">

                    {audioTrack ? (

                        <div className="h-16 w-24">

                            <BarVisualizer

                                state={state}

                                trackRef={audioTrack}

                                barCount={7}

                                className="staypilot-visualizer"

                            />

                        </div>

                    ) : (

                        <AudioLines className="h-12 w-12" />

                    )}

                </div>

            </div>

            <div className="space-y-2 text-center">

                <h2 className="text-2xl font-semibold">

                    {label}

                </h2>

                <p className="text-sm text-muted-foreground">

                    {state === "speaking"

                        ? "StayPilot AI is responding."

                        : state === "thinking"

                            ? "Processing your request."

                            : state === "listening"

                                ? "How can I assist you today?"

                                : "Preparing your voice assistant."
                    }

                </p>

            </div>

        </div>
    )
}
