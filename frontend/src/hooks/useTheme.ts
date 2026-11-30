import { useEffect, useState } from "react"


export type Theme = "light" | "dark"

// Must match the inline script in index.html.
const STORAGE_KEY = "staypilot-theme"


function getInitialTheme(): Theme {

    const stored = localStorage.getItem(STORAGE_KEY)

    if (stored === "light" || stored === "dark") {
        return stored
    }

    return window.matchMedia("(prefers-color-scheme: dark)").matches
        ? "dark"
        : "light"
}


export function useTheme() {

    const [theme, setTheme] = useState<Theme>(getInitialTheme)


    useEffect(() => {

        document.documentElement.classList.toggle(
            "dark",
            theme === "dark"
        )

    }, [theme])


    function toggleTheme() {

        setTheme((current) => {

            const next = current === "dark" ? "light" : "dark"

            localStorage.setItem(STORAGE_KEY, next)

            return next
        })
    }


    return { theme, toggleTheme }
}
