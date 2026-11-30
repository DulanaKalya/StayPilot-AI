import { Bot, UserRound } from "lucide-react"

import ReactMarkdown from "react-markdown"

import remarkGfm from "remark-gfm"

import { cn } from "@/lib/utils"

import type { Message } from "../types/chat.types"


interface ChatMessageProps {

    message: Message
}


export function ChatMessage({
    message
}: ChatMessageProps) {

    const isUser = message.role === "user"

    const Icon = isUser ? UserRound : Bot

    return (

        <div
            className={cn(
                "flex items-start gap-3",
                isUser && "flex-row-reverse"
            )}
        >

            <div
                className={cn(
                    "flex h-9 w-9 shrink-0 items-center justify-center rounded-xl",
                    isUser
                        ? "bg-primary text-primary-foreground"
                        : "bg-secondary text-primary"
                )}
            >

                <Icon className="h-5 w-5" />

            </div>

            <div
                className={cn(
                    "min-w-0 max-w-[85%] space-y-1",
                    isUser && "items-end text-right"
                )}
            >

                <p className="px-1 text-xs text-muted-foreground">

                    {isUser ? "You" : "StayPilot AI"}

                </p>

                <div
                    className={cn(
                        "rounded-2xl px-4 py-3 text-sm leading-relaxed break-words",
                        isUser
                            ? "rounded-tr-sm bg-primary text-primary-foreground"
                            : "rounded-tl-sm border bg-card text-card-foreground"
                    )}
                >

                    {isUser ? (

                        <p className="whitespace-pre-wrap text-left">

                            {message.content}

                        </p>

                    ) : (

                        <div className="space-y-3 text-left [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:list-decimal [&_ol]:pl-5 [&_li]:my-1 [&_h1]:font-semibold [&_h2]:font-semibold [&_h3]:font-semibold [&_pre]:overflow-x-auto [&_pre]:rounded-md [&_pre]:bg-muted [&_pre]:p-3">

                            <ReactMarkdown

                                remarkPlugins={[remarkGfm]}

                                skipHtml

                                components={{

                                    table: ({ children }) => (

                                        <div className="my-3 overflow-x-auto rounded-lg border">

                                            <table className="w-full border-collapse text-xs">

                                                {children}

                                            </table>

                                        </div>
                                    ),

                                    th: ({ children }) => (

                                        <th className="border-b bg-secondary px-3 py-2 text-left font-semibold">

                                            {children}

                                        </th>
                                    ),

                                    td: ({ children }) => (

                                        <td className="border-b px-3 py-2">

                                            {children}

                                        </td>
                                    ),

                                    a: ({ children }) => (

                                        <span className="underline">
                                            {children}
                                        </span>
                                    ),

                                    img: ({ alt }) => (

                                        <span>
                                            {alt || "[Image omitted]"}
                                        </span>
                                    )
                                }}
                            >

                                {message.content}

                            </ReactMarkdown>

                        </div>
                    )}

                </div>

                <p className="px-1 text-xs text-muted-foreground">

                    {new Date(message.createdAt)
                        .toLocaleTimeString([], {
                            hour: "2-digit",
                            minute: "2-digit"
                        })
                    }

                </p>

            </div>

        </div>
    )
}
