import { Route, Routes, Link } from "react-router"

import { AppLayout } from "@/components/layout/AppLayout"

import { OverviewPage } from "@/pages/OverviewPage"
import { ChatPage } from "@/pages/ChatPage"
import { VoicePage } from "@/pages/VoicePage"
import { ReservationsPage } from "@/pages/ReservationsPage"
import { GuestServicesPage } from "@/pages/GuestServicesPage"
import { PreferencesPage } from "@/pages/PreferencesPage"

import { useChat } from "@/features/chat/hooks/useChat"


function NotFoundPage() {

    return (

        <div className="flex min-h-[60vh] flex-col items-center justify-center gap-4 text-center">

            <h1 className="text-6xl font-semibold text-primary">
                404
            </h1>

            <p className="text-muted-foreground">
                The requested page does not exist.
            </p>

            <Link
                to="/"
                className="rounded-lg bg-primary px-5 py-3 text-sm text-primary-foreground"
            >

                Return to overview

            </Link>

        </div>
    )
}


export function AppRoutes() {

    // Held here so the conversation survives navigating away from /chat.
    const chat = useChat()

    return (

        <Routes>

            <Route element={<AppLayout />}>

                <Route
                    index
                    element={<OverviewPage />}
                />

                <Route
                    path="/chat"
                    element={<ChatPage chat={chat} />}
                />

                <Route
                    path="/voice"
                    element={<VoicePage />}
                />

                <Route
                    path="/reservations"
                    element={<ReservationsPage />}
                />

                <Route
                    path="/guest-services"
                    element={<GuestServicesPage />}
                />

                <Route
                    path="/preferences"
                    element={<PreferencesPage />}
                />

                <Route
                    path="*"
                    element={<NotFoundPage />}
                />

            </Route>

        </Routes>
    )
}
