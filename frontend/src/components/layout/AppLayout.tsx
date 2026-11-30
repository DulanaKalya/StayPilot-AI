import { Outlet } from "react-router"

import { Sidebar } from "@/components/layout/Sidebar"
import { Header } from "@/components/layout/Header"


export function AppLayout() {

    return (

        <div className="flex min-h-screen bg-background">

            <Sidebar />

            <div className="flex min-w-0 flex-1 flex-col">

                <Header />

                <main className="flex-1 p-4 sm:p-6 lg:p-8">

                    <div className="mx-auto max-w-7xl">

                        <Outlet />

                    </div>

                </main>

            </div>

        </div>
    )
}
