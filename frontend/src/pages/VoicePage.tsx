import {

    Mic,
    AudioLines,
    Loader2,
    AlertCircle,
    ShieldCheck

} from "lucide-react"

import {
    LiveKitRoom
} from "@livekit/components-react"

import {
    Button
} from "@/components/ui/button"

import {
    Card,
    CardContent
} from "@/components/ui/card"

import {
    useVoiceSession
} from "@/features/voice/hooks/useVoiceSession"

import {
    VoiceRoom
} from "@/features/voice/components/VoiceRoom"


export function VoicePage() {

    const voice = useVoiceSession()


    return (

        <div className="space-y-6">

            {/* Page header */}

            <section>

                <h1 className="text-3xl font-semibold tracking-tight">

                    Voice Assistant

                </h1>

                <p className="mt-2 text-muted-foreground">

                    Speak naturally with your personal
                    AI-powered hotel concierge.

                </p>

            </section>

            {/* Connection error */}

            {voice.error && (

                <div

                    role="alert"

                    className="flex items-start gap-3 rounded-xl border border-destructive/25 bg-destructive/10 p-4 text-sm text-destructive"
                >

                    <AlertCircle className="h-5 w-5 shrink-0" />

                    <div>

                        <p className="font-medium">

                            Voice session unavailable

                        </p>

                        <p className="mt-1">

                            {voice.error}

                        </p>

                    </div>

                </div>

            )}

            {/* Connected voice experience */}

            {voice.session ? (

                <LiveKitRoom

                    key={voice.session.room_name}

                    token={
                        voice.session.participant_token
                    }

                    serverUrl={
                        voice.session.server_url
                    }

                    connect={true}

                    audio={true}

                    video={false}

                    onDisconnected={
                        voice.endSession
                    }

                    onError={() => {

                        voice.failSession(
                            "Unable to establish or maintain " +
                            "the LiveKit connection."
                        )
                    }}
                >

                    <VoiceRoom

                        onEnd={voice.endSession}
                    />

                </LiveKitRoom>

            ) : (

                <Card>

                    <CardContent className="flex min-h-[480px] flex-col items-center justify-center gap-6 p-8 text-center">

                        <div className="relative flex h-56 w-56 items-center justify-center">

                            <div className="absolute inset-0 rounded-full border border-primary/10 bg-primary/5" />

                            <div className="absolute inset-5 rounded-full bg-primary/10" />

                            <div className="absolute inset-10 rounded-full bg-primary/10" />

                            <div className="relative flex h-32 w-32 items-center justify-center rounded-full bg-primary text-primary-foreground shadow-xl">

                                {voice.isStarting ? (

                                    <Loader2 className="h-12 w-12 animate-spin" />

                                ) : (

                                    <AudioLines className="h-12 w-12" />

                                )}

                            </div>

                        </div>

                        <div className="space-y-2">

                            <h2 className="text-2xl font-semibold">

                                {voice.isStarting

                                    ? "Preparing your session..."

                                    : "Ready to assist"
                                }

                            </h2>

                            <p className="max-w-md text-sm text-muted-foreground">

                                Ask about hotel facilities,
                                reservations or guest services
                                using your microphone.

                            </p>

                        </div>

                        <Button

                            size="lg"

                            disabled={voice.isStarting}

                            onClick={() => {

                                void voice.startSession()

                            }}
                        >

                            {voice.isStarting ? (

                                <Loader2 className="h-5 w-5 animate-spin" />

                            ) : (

                                <Mic className="h-5 w-5" />

                            )}

                            {voice.isStarting

                                ? "Connecting..."

                                : "Start conversation"
                            }

                        </Button>

                        {voice.isStarting && (

                            <Button

                                variant="ghost"

                                onClick={voice.endSession}
                            >

                                Cancel

                            </Button>

                        )}

                        <div className="flex items-center gap-2 text-xs text-muted-foreground">

                            <ShieldCheck className="h-4 w-4" />

                            Private demo voice room

                        </div>

                    </CardContent>

                </Card>

            )}

            <p className="text-center text-xs text-muted-foreground">

                Voice and transcription are processed by
                external AI services. Use synthetic guest data only.

            </p>

        </div>
    )
}
