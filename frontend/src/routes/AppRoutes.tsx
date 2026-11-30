import { Route, Routes, Link } from "react-router"

import { AppLayout } from "@/components/layout/AppLayout"

import { OverviewPage } from "@/pages/OverviewPage"
import { PlaceholderPage } from "@/pages/PlaceholderPage"

import { ChatPage } from "@/pages/ChatPage"

import { navigation } from "@/config/navigation"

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

                {navigation
                    .filter(
                        (item) =>
                            item.path !== "/" &&
                            item.path !== "/chat"
                    )
                    .map((item) => (

                        <Route
                            key={item.path}
                            path={item.path}
                            element={
                                <PlaceholderPage
                                    title={item.title}
                                    description={item.description}
                                    icon={item.icon}
                                />
                            }
                        />

                    ))
                }

                <Route
                    path="*"
                    element={<NotFoundPage />}
                />

            </Route>

        </Routes>
    )
}

