import { Hotel, UserRound } from "lucide-react"
import { NavLink, useLocation } from "react-router"

import { navigation } from "@/config/navigation"
import { cn } from "@/lib/utils"

import { ThemeToggle } from "./ThemeToggle"


export function Header() {

    const location = useLocation()

    const currentPage = navigation.find(
        (item) => item.path === location.pathname
    )

    return (

        <header className="sticky top-0 z-20 border-b bg-background/80 backdrop-blur-md">

            <div className="flex h-16 items-center justify-between gap-4 px-4 sm:px-8">

                <div className="flex items-center gap-3">

                    <Hotel className="h-6 w-6 text-primary lg:hidden" />

                    <div>

                        <h2 className="text-base font-semibold text-foreground">
                            {currentPage?.title ?? "Page not found"}
                        </h2>

                        <p className="hidden text-xs text-muted-foreground sm:block">
                            {currentPage?.description}
                        </p>

                    </div>

                </div>

                <div className="flex items-center gap-3">

                    <ThemeToggle />

                    <span className="hidden text-sm text-muted-foreground sm:block">
                        Demo Guest
                    </span>

                    <div className="rounded-full bg-secondary p-2">
                        <UserRound className="h-5 w-5 text-primary" />
                    </div>

                </div>

            </div>

            {/* Mobile navigation */}

            <nav
                aria-label="Mobile navigation"
                className="flex gap-2 overflow-x-auto border-t px-4 py-2 lg:hidden"
            >

                {navigation.map((item) => {

                    const Icon = item.icon

                    return (

                        <NavLink
                            key={item.path}
                            to={item.path}
                            end={item.path === "/"}
                            className={({ isActive }) =>
                                cn(
                                    "flex shrink-0 items-center gap-2 rounded-lg px-3 py-2 text-xs",
                                    isActive
                                        ? "bg-primary text-primary-foreground"
                                        : "text-muted-foreground hover:bg-secondary"
                                )
                            }
                        >

                            <Icon className="h-4 w-4" />

                            {item.title}

                        </NavLink>

                    )
                })}

            </nav>

        </header>
    )
}