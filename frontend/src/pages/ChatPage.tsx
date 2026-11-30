import { useMutation } from "@tanstack/react-query"

import {
    MessageSquare,
    Loader2,
    CheckCircle2
} from "lucide-react"

import { Button } from "@/components/ui/button"

import {
    Card,
    CardHeader,
    CardTitle,
    CardDescription,
    CardContent
} from "@/components/ui/card"

import {
    sendChatMessage
} from "@/features/chat/api/chatApi"

import {
    getApiErrorMessage
} from "@/api/errors"


export function ChatPage() {

    const chatMutation = useMutation({

        mutationFn: sendChatMessage
    })

    function testConnection() {

        chatMutation.mutate({

            message: "What room categories do you offer?"
        })
    }

    return (

        <div className="mx-auto max-w-3xl space-y-6">

            <div>

                <h1 className="text-3xl font-semibold">

                    AI Chat

                </h1>

                <p className="mt-2 text-muted-foreground">

                    Test the connection to our
                    LangGraph backend.

                </p>

            </div>

            <Card>

                <CardHeader>

                    <MessageSquare className="mb-2 h-7 w-7 text-primary" />

                    <CardTitle>

                        Backend Connection Test

                    </CardTitle>

                    <CardDescription>

                        Send a test message to StayPilot AI.

                    </CardDescription>

                </CardHeader>

                <CardContent className="space-y-5">

                    <Button
                        onClick={testConnection}
                        disabled={!chatMutation.isIdle}
                    >

                        {chatMutation.isPending && (

                            <Loader2 className="mr-2 h-4 w-4 animate-spin" />

                        )}

                        {chatMutation.isPending
                            ? "Processing..."
                            : "Test backend connection"
                        }

                    </Button>

                    {chatMutation.isError && (

                        <div className="rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">

                            {getApiErrorMessage(
                                chatMutation.error
                            )}

                        </div>

                    )}

                    {chatMutation.isSuccess && (

                        <div className="space-y-4">

                            <div className="flex items-center gap-2 text-sm font-medium text-green-700">

                                <CheckCircle2 className="h-5 w-5" />

                                Backend connected successfully.

                            </div>

                            <div className="rounded-lg bg-secondary p-4">

                                <p className="mb-2 text-sm font-medium">

                                    Assistant response

                                </p>

                                <p className="whitespace-pre-wrap text-sm">

                                    {chatMutation.data.response}

                                </p>

                            </div>

                            <div className="space-y-2 break-all text-sm text-muted-foreground">

                                <p>
                                    Thread ID: {chatMutation.data.thread_id}
                                </p>

                                <p>
                                    Status: {chatMutation.data.status}
                                </p>

                                <p>
                                    LLM calls: {chatMutation.data.llm_calls}
                                </p>

                            </div>

                        </div>

                    )}

                </CardContent>

            </Card>

        </div>
    )
}