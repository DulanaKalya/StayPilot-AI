import { useState } from "react"

import { Send, Loader2 } from "lucide-react"

import { Button } from "@/components/ui/button"

import { Textarea } from "@/components/ui/textarea"


interface ChatInputProps {

    onSend: (message: string) => Promise<void>

    disabled: boolean

    isSending: boolean
}


export function ChatInput({
    onSend,
    disabled,
    isSending
}: ChatInputProps) {

    const [message, setMessage] = useState("")


    function submitMessage() {

        const text = message.trim()

        if (!text || disabled || isSending) {
            return
        }

        setMessage("")

        void onSend(text)
    }


    return (

        <div className="space-y-2">

            <form
                className="flex items-end gap-2 rounded-xl border bg-background p-2"

                onSubmit={(event) => {
                    event.preventDefault()
                    submitMessage()
                }}
            >

                <Textarea

                    value={message}

                    onChange={(event) =>
                        setMessage(event.target.value)
                    }

                    placeholder="Ask your AI concierge anything..."

                    aria-label="Chat message"

                    disabled={disabled}

                    maxLength={2000}

                    rows={2}

                    className="min-h-12 resize-none border-0 bg-transparent shadow-none focus-visible:ring-0 dark:bg-transparent"

                    onKeyDown={(event) => {

                        if (
                            event.key === "Enter" &&
                            !event.shiftKey &&
                            !event.nativeEvent.isComposing
                        ) {
                            event.preventDefault()

                            submitMessage()
                        }
                    }}
                />

                <Button

                    type="submit"

                    size="icon"

                    aria-label="Send message"

                    disabled={
                        disabled ||
                        isSending ||
                        !message.trim()
                    }
                >

                    {isSending ? (

                        <Loader2 className="h-5 w-5 animate-spin" />

                    ) : (

                        <Send className="h-5 w-5" />

                    )}

                </Button>

            </form>

            <div className="flex justify-between text-xs text-muted-foreground">

                <span>
                    Enter to send · Shift + Enter for new line
                </span>

                <span>
                    {message.length}/2000
                </span>

            </div>

        </div>
    )
}
