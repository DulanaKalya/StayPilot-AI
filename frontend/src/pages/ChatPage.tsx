import { useEffect, useRef } from "react"

import {
    Bot,
    Plus,
    AlertCircle
} from "lucide-react"

import { Button } from "@/components/ui/button"

import { ChatMessage } from
    "@/features/chat/components/ChatMessage"

import { ChatInput } from
    "@/features/chat/components/ChatInput"

import { ChatSuggestions } from
    "@/features/chat/components/ChatSuggestions"

import { ConfirmationCard } from
    "@/features/chat/components/ConfirmationCard"

import type { ChatController } from
    "@/features/chat/hooks/useChat"


interface ChatPageProps {

    chat: ChatController
}


export function ChatPage({
    chat
}: ChatPageProps) {

    const scrollRef =
        useRef<HTMLDivElement>(null)


    useEffect(() => {

        const container = scrollRef.current

        if (container) {

            container.scrollTo({
                top: container.scrollHeight,
                behavior: "smooth"
            })
        }

    }, [
        chat.messages,
        chat.isSending,
        chat.isConfirming,
        chat.pendingConfirmation,
        chat.error
    ])


    return (

        <div className="mx-auto flex min-h-[550px] h-[calc(100dvh-10rem)] max-w-5xl flex-col overflow-hidden rounded-2xl border bg-card shadow-sm">

            {/* Chat header */}

            <header className="flex shrink-0 items-center justify-between gap-3 border-b p-4 sm:px-6">

                <div className="flex items-center gap-3">

                    <div className="rounded-xl bg-primary p-3 text-primary-foreground">

                        <Bot className="h-6 w-6" />

                    </div>

                    <div>

                        <h1 className="font-semibold">

                            StayPilot AI

                        </h1>

                        <p className="text-xs text-muted-foreground">

                            Your personal hotel concierge

                        </p>

                    </div>

                </div>

                <Button

                    variant="outline"

                    size="sm"

                    onClick={chat.newChat}

                    disabled={
                        chat.isSending ||
                        chat.isConfirming ||
                        chat.isBlocked ||
                        !!chat.pendingConfirmation
                    }
                >

                    <Plus className="h-4 w-4" />

                    New chat

                </Button>

            </header>

            {/* Conversation */}

            <div

                ref={scrollRef}

                role="log"

                aria-label="Chat conversation"

                className="min-h-0 flex-1 space-y-6 overflow-y-auto bg-background p-4 sm:p-6"
            >

                {chat.messages.map((message) => (

                    <ChatMessage
                        key={message.id}
                        message={message}
                    />
                ))}

                {chat.messages.length === 1 &&
                    !chat.isBlocked && (

                    <ChatSuggestions

                        onSelect={chat.sendMessage}

                        disabled={!chat.canSend}
                    />
                )}

                {chat.isSending && (

                    <div className="flex items-start gap-3">

                        <div className="rounded-xl bg-secondary p-2">

                            <Bot className="h-5 w-5 text-primary" />

                        </div>

                        <div className="flex items-center gap-2 rounded-2xl border bg-card px-5 py-4">

                            {[0, 150, 300].map((delay) => (

                                <span

                                    key={delay}

                                    className="h-2 w-2 animate-bounce rounded-full bg-primary/60"

                                    style={{
                                        animationDelay: `${delay}ms`
                                    }}
                                />
                            ))}

                            <span className="ml-2 text-xs text-muted-foreground">

                                Thinking...

                            </span>

                        </div>

                    </div>
                )}

                {/* Human-in-the-loop confirmation */}

                {chat.pendingConfirmation && (

                    <div className="sm:ml-12">

                        <ConfirmationCard

                            key={chat.pendingConfirmation.action_id}

                            confirmation={chat.pendingConfirmation}

                            onDecision={chat.confirmAction}

                            isConfirming={chat.isConfirming}

                            disabled={!chat.canConfirm}
                        />

                    </div>
                )}

                {chat.error && (

                    <div

                        role="alert"

                        className="space-y-2 rounded-xl border border-destructive/25 bg-destructive/10 p-4 text-sm text-destructive"
                    >

                        <div className="flex items-center gap-2 font-medium">

                            <AlertCircle className="h-5 w-5" />

                            Unable to verify request

                        </div>

                        <p>{chat.error}</p>

                        <p>

                            Verify the previous request before
                            starting another conversation.
                            It will not be retried automatically.

                        </p>

                    </div>
                )}

            </div>

            {/* Message composer */}

            <footer className="shrink-0 space-y-2 border-t bg-card p-4">

                {chat.pendingConfirmation && (

                    <p className="text-center text-xs text-warning">

                        {chat.isBlocked
                            ? "The operation outcome must be verified."
                            : chat.isConfirming
                                ? "Processing your decision..."
                                : "Approve or reject the proposed action to continue."
                        }

                    </p>
                )}

                <ChatInput

                    onSend={chat.sendMessage}

                    disabled={!chat.canSend}

                    isSending={
                        chat.isSending ||
                        chat.isConfirming
                    }
                />

                <p className="text-center text-xs text-muted-foreground">

                    AI-powered guest assistance · Azure Bay Resort

                </p>

            </footer>

        </div>
    )
}
