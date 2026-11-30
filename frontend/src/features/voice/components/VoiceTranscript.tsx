import { useEffect, useRef } from "react"

import {
    useTranscriptions,
    useLocalParticipant
} from "@livekit/components-react"

import {
    Bot,
    UserRound,
    AudioLines
} from "lucide-react"

import {
    Card,
    CardContent,
    CardHeader,
    CardTitle,
    CardDescription
} from "@/components/ui/card"

import { cn } from "@/lib/utils"


export function VoiceTranscript() {

    const transcriptions =
        useTranscriptions()

    const { localParticipant } =
        useLocalParticipant()

    const scrollRef =
        useRef<HTMLDivElement>(null)


    useEffect(() => {

        const container = scrollRef.current

        if (container) {

            container.scrollTop =
                container.scrollHeight
        }

    }, [transcriptions])


    return (

        <Card className="min-w-0">

            <CardHeader>

                <CardTitle className="flex items-center gap-2">

                    <AudioLines className="h-5 w-5 text-primary" />

                    Live transcript

                </CardTitle>

                <CardDescription>

                    Your real-time voice conversation.

                </CardDescription>

            </CardHeader>

            <CardContent>

                <div

                    ref={scrollRef}

                    role="log"

                    aria-label="Voice conversation transcript"

                    className="h-96 space-y-4 overflow-y-auto pr-2"
                >

                    {transcriptions.length === 0 && (

                        <div className="flex h-full flex-col items-center justify-center gap-3 text-center">

                            <AudioLines className="h-10 w-10 text-muted-foreground/50" />

                            <p className="text-sm text-muted-foreground">

                                Your conversation will appear here.

                            </p>

                        </div>

                    )}

                    {transcriptions.map((transcription) => {

                        const isUser =

                            transcription.participantInfo.identity ===
                            localParticipant.identity

                        const Icon =
                            isUser ? UserRound : Bot

                        return (

                            <div

                                key={transcription.streamInfo.id}

                                className={cn(

                                    "flex items-start gap-2",

                                    isUser && "flex-row-reverse"
                                )}
                            >

                                <div className="rounded-lg bg-secondary p-2">

                                    <Icon className="h-4 w-4 text-primary" />

                                </div>

                                <div className="min-w-0 max-w-[85%] space-y-1">

                                    <p
                                        className={cn(

                                            "text-xs text-muted-foreground",

                                            isUser && "text-right"
                                        )}
                                    >

                                        {isUser

                                            ? "You"

                                            : "StayPilot AI"
                                        }

                                    </p>

                                    <div

                                        className={cn(

                                            "rounded-xl p-3 text-sm leading-relaxed break-words",

                                            isUser

                                                ? "bg-primary text-primary-foreground"

                                                : "bg-secondary"
                                        )}
                                    >

                                        {transcription.text}

                                    </div>

                                </div>

                            </div>
                        )
                    })}

                </div>

            </CardContent>

        </Card>
    )
}
