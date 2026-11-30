import { Hotel, UserRound } from "lucide-react"
import { NavLink } from "react-router"

import { navigation } from "@/config/navigation"
import { cn } from "@/lib/utils"


export function Sidebar() {

    return (

        <aside className="hidden h-screen w-64 shrink-0 flex-col bg-sidebar text-sidebar-foreground lg:sticky lg:top-0 lg:flex">

            {/* Brand */}

            <div className="flex items-center gap-3 px-6 py-7">

                <div className="rounded-xl bg-sidebar-accent p-3">
                    <Hotel className="h-6 w-6 text-sidebar-primary" />
                </div>

                <div>
                    <h1 className="text-lg font-semibold">
                        StayPilot AI
                    </h1>

                    <p className="text-xs opacity-60">
                        Azure Bay Resort
                    </p>
                </div>

            </div>

            <div className="mx-5 border-t border-sidebar-border" />

            {/* Navigation */}

            <nav
                aria-label="Main navigation"
                className="flex-1 space-y-1 overflow-y-auto px-4 py-6"
            >

                <p className="mb-4 px-3 text-xs font-medium tracking-wider opacity-50">
                    WORKSPACE
                </p>

                {navigation.map((item) => {

                    const Icon = item.icon

                    return (

                        <NavLink
                            key={item.path}
                            to={item.path}
                            end={item.path === "/"}
                            className={({ isActive }) =>
                                cn(
                                    "flex items-center gap-3 rounded-lg px-3 py-3 text-sm transition-colors",
                                    isActive
                                        ? "bg-sidebar-accent text-sidebar-accent-foreground"
                                        : "opacity-75 hover:bg-sidebar-accent hover:opacity-100"
                                )
                            }
                        >

                            <Icon className="h-5 w-5 shrink-0" />

                            {item.title}

                        </NavLink>

                    )
                })}

            </nav>

            {/* Demo guest profile */}

            <div className="border-t border-sidebar-border p-5">

                <div className="flex items-center gap-3">

                    <div className="rounded-full bg-sidebar-accent p-3">
                        <UserRound className="h-5 w-5" />
                    </div>

                    <div>

                        <p className="text-sm font-medium">
                            Demo Guest
                        </p>

                        <p className="text-xs opacity-60">
                            Guest workspace
                        </p>

                    </div>

                </div>

            </div>

        </aside>
    )
}