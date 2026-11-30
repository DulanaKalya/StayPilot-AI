import { useState } from "react"

import {
    RoomAudioRenderer,
    StartAudio,
    useConnectionState
} from "@livekit/components-react"

import { ConnectionState } from "livekit-client"

import { Badge } from "@/components/ui/badge"

import {
    Card,
    CardContent,
    CardHeader,
    CardTitle
} from "@/components/ui/card"

import { VoiceOrb } from "./VoiceOrb"

import { VoiceControls } from "./VoiceControls"

import { VoiceTranscript } from "./VoiceTranscript"


interface VoiceRoomProps {

    onEnd: () => void
}


export function VoiceRoom({

    onEnd

}: VoiceRoomProps) {

    const [speakerMuted, setSpeakerMuted] =
        useState(false)

    const connectionState =
        useConnectionState()

    const isConnected =
        connectionState === ConnectionState.Connected


    return (

        <div className="grid gap-6 xl:grid-cols-[1fr_0.9fr]">

            <Card>

                <CardHeader>

                    <div className="flex items-center justify-between gap-3">

                        <CardTitle>

                            Voice conversation

                        </CardTitle>

                        <Badge variant="outline">

                            <span
                                className={
                                    isConnected

                                        ? "h-2 w-2 rounded-full bg-green-500"

                                        : "h-2 w-2 rounded-full bg-amber-500"
                                }
                            />

                            {isConnected

                                ? "Connected"

                                : connectionState
                            }

                        </Badge>

                    </div>

                </CardHeader>

                <CardContent className="space-y-6">

                    <VoiceOrb />

                    <VoiceControls

                        speakerMuted={speakerMuted}

                        onToggleSpeaker={() => {

                            setSpeakerMuted(
                                (previous) => !previous
                            )
                        }}

                        onEnd={onEnd}
                    />

                    {speakerMuted && (

                        <p className="text-center text-xs text-amber-700">

                            Assistant audio is muted.
                            Do not approve actions without
                            hearing the complete proposal.

                        </p>

                    )}

                    <div className="flex justify-center">

                        <StartAudio

                            label="Enable assistant audio"

                            className="rounded-lg bg-primary px-4 py-2 text-sm text-primary-foreground"
                        />

                    </div>

                </CardContent>

            </Card>

            <VoiceTranscript />

            <RoomAudioRenderer

                muted={speakerMuted}
            />

        </div>
    )
}
