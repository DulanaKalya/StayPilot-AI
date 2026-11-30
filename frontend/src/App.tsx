import { useState } from "react"

import {
    Hotel,
    MessageSquare,
    Mic,
    CheckCircle2
} from "lucide-react"

import { Button } from "@/components/ui/button"

import {
    Card,
    CardContent,
    CardDescription,
    CardHeader,
    CardTitle
} from "@/components/ui/card"

import { Badge } from "@/components/ui/badge"
import { Input } from "@/components/ui/input"


function App() {

    const [message, setMessage] = useState("")
    const [submitted, setSubmitted] = useState(false)

    return (

        <main className="min-h-screen bg-background p-6">

            <div className="mx-auto max-w-4xl space-y-8">

                <header className="flex items-center gap-3">

                    <div className="rounded-xl bg-primary p-3 text-primary-foreground">
                        <Hotel className="h-6 w-6" />
                    </div>

                    <div>
                        <h1 className="text-xl font-semibold">
                            StayPilot AI
                        </h1>

                        <p className="text-sm text-muted-foreground">
                            Azure Bay Resort
                        </p>
                    </div>

                </header>

                <section className="rounded-2xl bg-primary p-8 text-primary-foreground">

                    <Badge variant="secondary">
                        AI-Powered Hospitality
                    </Badge>

                    <h2 className="mt-5 text-4xl font-semibold tracking-tight">
                        Your personal concierge
                    </h2>

                    <p className="mt-3 max-w-lg text-sm opacity-80">
                        Discover a more convenient and
                        personalized hotel experience with
                        StayPilot AI.
                    </p>

                </section>

                <div className="grid gap-4 sm:grid-cols-2">

                    <Card>

                        <CardHeader>

                            <MessageSquare className="mb-2 h-7 w-7 text-primary" />

                            <CardTitle>
                                AI Chat
                            </CardTitle>

                            <CardDescription>
                                Get instant assistance with your stay.
                            </CardDescription>

                        </CardHeader>

                        <CardContent>

                            <Button className="w-full" disabled>
                                Start chatting
                            </Button>

                        </CardContent>

                    </Card>

                    <Card>

                        <CardHeader>

                            <Mic className="mb-2 h-7 w-7 text-primary" />

                            <CardTitle>
                                Voice Assistant
                            </CardTitle>

                            <CardDescription>
                                Speak naturally with your AI concierge.
                            </CardDescription>

                        </CardHeader>

                        <CardContent>

                            <Button
                                variant="outline"
                                className="w-full"
                                disabled
                            >
                                Start conversation
                            </Button>

                        </CardContent>

                    </Card>

                </div>

                <Card>

                    <CardHeader>

                        <CardTitle>
                            Design System Test
                        </CardTitle>

                        <CardDescription>
                            Test input fields and interactive components.
                        </CardDescription>

                    </CardHeader>

                    <CardContent className="space-y-4">

                        <form
                            className="flex flex-col gap-3 sm:flex-row"
                            onSubmit={(event) => {
                                event.preventDefault()
                                setSubmitted(true)
                            }}
                        >

                            <Input
                                placeholder="Enter a test message..."
                                value={message}
                                onChange={(event) => {
                                    setMessage(event.target.value)
                                    setSubmitted(false)
                                }}
                            />

                            <Button
                                type="submit"
                                disabled={!message.trim()}
                            >
                                Test
                            </Button>

                        </form>

                        {submitted && (

                            <div className="flex items-center gap-2 rounded-lg bg-secondary p-3 text-sm text-secondary-foreground">

                                <CheckCircle2 className="h-5 w-5 shrink-0" />

                                Component test successful!

                            </div>

                        )}

                    </CardContent>

                </Card>

            </div>

        </main>
    )
}

export default App
