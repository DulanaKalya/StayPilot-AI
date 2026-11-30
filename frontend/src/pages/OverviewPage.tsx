import {
    ArrowRight,
    CalendarDays,
    ConciergeBell,
    MessageSquare,
    Mic,
    Settings,
    Sparkles
} from "lucide-react"

import { Link } from "react-router"

import {
    Card,
    CardContent,
    CardHeader,
    CardTitle,
    CardDescription
} from "@/components/ui/card"


const quickActions = [
    {
        title: "AI Chat",
        description: "Get instant answers about rooms, facilities and your stay.",
        path: "/chat",
        icon: MessageSquare
    },
    {
        title: "Voice Assistant",
        description: "Have a natural real-time conversation with your concierge.",
        path: "/voice",
        icon: Mic
    },
    {
        title: "Reservations",
        description: "View and manage your hotel reservations.",
        path: "/reservations",
        icon: CalendarDays
    },
    {
        title: "Guest Services",
        description: "Request housekeeping, room service or other assistance.",
        path: "/guest-services",
        icon: ConciergeBell
    }
]


export function OverviewPage() {

    return (

        <div className="space-y-8">

            {/* Welcome section */}

            <section>

                <p className="text-xs font-medium uppercase tracking-widest text-muted-foreground">
                    Azure Bay Resort
                </p>

                <h1 className="mt-2 text-3xl font-semibold tracking-tight sm:text-4xl">
                    Welcome to StayPilot
                </h1>

                <p className="mt-2 text-muted-foreground">
                    Your intelligent companion for a comfortable stay.
                </p>

            </section>

            {/* Hero section */}

            <section className="relative overflow-hidden rounded-2xl bg-primary px-6 py-10 text-primary-foreground sm:px-10">

                <div className="pointer-events-none absolute -right-16 -top-24 h-72 w-72 rounded-full border border-white/10" />

                <div className="pointer-events-none absolute -bottom-40 right-8 h-80 w-80 rounded-full border border-white/10" />

                <div className="relative max-w-2xl">

                    <div className="flex items-center gap-2 text-sm text-[#e4c795]">

                        <Sparkles className="h-4 w-4" />

                        Personal AI concierge

                    </div>

                    <h2 className="mt-5 text-3xl font-semibold tracking-tight sm:text-4xl">

                        How can we assist you today?

                    </h2>

                    <p className="mt-4 max-w-xl leading-relaxed text-white/75">

                        Explore hotel facilities, book your next stay,
                        request services or simply have a conversation
                        with your AI-powered concierge.

                    </p>

                    <div className="mt-7 flex flex-wrap gap-3">

                        <Link
                            to="/chat"
                            className="inline-flex items-center gap-2 rounded-lg bg-white px-5 py-3 text-sm font-medium text-primary transition-colors hover:bg-white/90"
                        >

                            <MessageSquare className="h-4 w-4" />

                            Start chatting

                        </Link>

                        <Link
                            to="/voice"
                            className="inline-flex items-center gap-2 rounded-lg border border-white/30 px-5 py-3 text-sm font-medium transition-colors hover:bg-white/10"
                        >

                            <Mic className="h-4 w-4" />

                            Start speaking

                        </Link>

                    </div>

                </div>

            </section>

            {/* Quick actions */}

            <section className="space-y-4">

                <h2 className="text-lg font-semibold">
                    Explore your workspace
                </h2>

                <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">

                    {quickActions.map((action) => {

                        const Icon = action.icon

                        return (

                            <Link
                                key={action.path}
                                to={action.path}
                                className="group"
                            >

                                <Card className="h-full transition-all group-hover:border-primary/40 group-hover:shadow-md">

                                    <CardHeader>

                                        <div className="mb-3 w-fit rounded-xl bg-secondary p-3">

                                            <Icon className="h-6 w-6 text-primary" />

                                        </div>

                                        <CardTitle>
                                            {action.title}
                                        </CardTitle>

                                        <CardDescription>
                                            {action.description}
                                        </CardDescription>

                                    </CardHeader>

                                    <CardContent>

                                        <span className="flex items-center gap-2 text-sm font-medium text-primary">

                                            Open

                                            <ArrowRight className="h-4 w-4 transition-transform group-hover:translate-x-1" />

                                        </span>

                                    </CardContent>

                                </Card>

                            </Link>

                        )
                    })}

                </div>

            </section>

            {/* Personalization */}

            <Card>

                <CardContent className="flex flex-wrap items-center justify-between gap-4 py-2">

                    <div className="flex items-center gap-4">

                        <div className="rounded-xl bg-secondary p-3">
                            <Settings className="h-6 w-6 text-primary" />
                        </div>

                        <div>

                            <h3 className="font-semibold">
                                Make your stay personal
                            </h3>

                            <p className="mt-1 text-sm text-muted-foreground">
                                Manage your room, meal and other preferences.
                            </p>

                        </div>

                    </div>

                    <Link
                        to="/preferences"
                        className="rounded-lg border px-4 py-2 text-sm font-medium hover:bg-secondary"
                    >

                        View preferences

                    </Link>

                </CardContent>

            </Card>

        </div>
    )
}