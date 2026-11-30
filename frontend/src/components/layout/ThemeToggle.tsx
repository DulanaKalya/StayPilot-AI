import { Moon, Sun } from "lucide-react"

import { Button } from "@/components/ui/button"

import { useTheme } from "@/hooks/useTheme"


export function ThemeToggle() {

    const { theme, toggleTheme } = useTheme()

    const isDark = theme === "dark"

    return (

        <Button
            variant="ghost"
            size="icon"
            className="rounded-full"
            aria-label={isDark ? "Switch to light mode" : "Switch to dark mode"}
            title={isDark ? "Light mode" : "Dark mode"}
            onClick={toggleTheme}
        >

            {isDark ? (
                <Sun className="h-5 w-5" />
            ) : (
                <Moon className="h-5 w-5" />
            )}

        </Button>
    )
}
