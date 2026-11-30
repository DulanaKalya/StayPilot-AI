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
        icon: MessageSquare,
        image: "/images/card-ocean-deck.jpg",
        imageAlt: "Sun loungers on a wooden deck overlooking the ocean"
    },
    {
        title: "Voice Assistant",
        description: "Have a natural real-time conversation with your concierge.",
        path: "/voice",
        icon: Mic,
        image: "/images/card-poolside-lodge.jpg",
        imageAlt: "Poolside wooden lodge with lounge chairs at sunset"
    },
    {
        title: "Reservations",
        description: "View and manage your hotel reservations.",
        path: "/reservations",
        icon: CalendarDays,
        image: "/images/card-tropical-room.jpg",
        imageAlt: "Bright tropical guest room with teak furniture"
    },
    {
        title: "Guest Services",
        description: "Request housekeeping, room service or other assistance.",
        path: "/guest-services",
        icon: ConciergeBell,
        image: "/images/card-ocean-villa.jpg",
        imageAlt: "Ocean-view villa lounge opening onto a private deck"
    }
]


export function OverviewPage() {

    return (

        <div className="space-y-8">

            {/* Welcome section */}

            <section>

                <p className="text-xs font-semibold uppercase tracking-widest text-primary">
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

            <section className="relative overflow-hidden rounded-2xl bg-slate-900 px-6 py-12 text-white shadow-xl shadow-slate-900/15 sm:px-10 sm:py-16">

                <img
                    src="/images/hero-infinity-pool.jpg"
                    alt=""
                    className="pointer-events-none absolute inset-0 h-full w-full object-cover"
                />

                {/* Darken the left side so the text stays readable over the photo */}
                <div className="pointer-events-none absolute inset-0 bg-gradient-to-r from-slate-950/90 via-slate-950/60 to-slate-950/10" />

                <div className="relative max-w-2xl">

                    <div className="flex w-fit items-center gap-2 rounded-full bg-white/15 px-3 py-1 text-sm font-medium text-white ring-1 ring-white/25">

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
                            className="inline-flex items-center gap-2 rounded-lg bg-white px-5 py-3 text-sm font-medium text-brand-deep shadow-sm transition-colors hover:bg-white/90"
                        >

                            <MessageSquare className="h-4 w-4" />

                            Start chatting

                        </Link>

                        <Link
                            to="/voice"
                            className="inline-flex items-center gap-2 rounded-lg border border-white/30 bg-white/10 px-5 py-3 text-sm font-medium transition-colors hover:bg-white/10"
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

                                <Card className="h-full transition-all duration-200 group-hover:-translate-y-0.5 group-hover:ring-primary/30 group-hover:shadow-lg">

                                    <img
                                        src={action.image}
                                        alt={action.imageAlt}
                                        loading="lazy"
                                        className="h-36 w-full object-cover transition-transform duration-500 group-hover:scale-[1.03]"
                                    />

                                    <CardHeader>

                                        <div className="-mt-10 mb-3 w-fit rounded-xl bg-card p-3 shadow-soft ring-1 ring-foreground/[0.07]">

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