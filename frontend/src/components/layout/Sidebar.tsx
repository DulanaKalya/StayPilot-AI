import { Hotel, UserRound } from "lucide-react"
import { NavLink } from "react-router"

import { navigation } from "@/config/navigation"
import { cn } from "@/lib/utils"


export function Sidebar() {

    return (

        <aside className="hidden h-screen w-64 shrink-0 flex-col border-r border-sidebar-border bg-sidebar text-sidebar-foreground lg:sticky lg:top-0 lg:flex">

            {/* Brand */}

            <div className="flex items-center gap-3 px-6 py-7">

                <div className="rounded-xl bg-primary p-2.5 shadow-md shadow-emerald-900/20">
                    <Hotel className="h-5 w-5 text-primary-foreground" />
                </div>

                <div>
                    <h1 className="text-base font-semibold text-foreground">
                        StayPilot AI
                    </h1>

                    <p className="text-xs text-muted-foreground">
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

                <p className="mb-3 px-3 text-[11px] font-semibold tracking-wider text-muted-foreground/80">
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
                                    "flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm transition-colors",
                                    isActive
                                        ? "bg-sidebar-accent font-medium text-sidebar-accent-foreground"
                                        : "text-sidebar-foreground hover:bg-muted hover:text-foreground"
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

            <div className="p-4">

                <div className="flex items-center gap-3 rounded-xl bg-muted p-3">

                    <div className="rounded-full bg-card p-2 shadow-soft">
                        <UserRound className="h-4 w-4 text-primary" />
                    </div>

                    <div>

                        <p className="text-sm font-medium text-foreground">
                            Demo Guest
                        </p>

                        <p className="text-xs text-muted-foreground">
                            Guest workspace
                        </p>

                    </div>

                </div>

            </div>

        </aside>
    )
}