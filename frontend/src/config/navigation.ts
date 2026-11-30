import {
    LayoutDashboard,
    MessageSquare,
    Mic,
    CalendarDays,
    ConciergeBell,
    Settings
} from "lucide-react"


export const navigation = [
    {
        title: "Overview",
        path: "/",
        icon: LayoutDashboard,
        description: "Your personal hotel concierge"
    },
    {
        title: "AI Chat",
        path: "/chat",
        icon: MessageSquare,
        description: "Chat with your intelligent concierge"
    },
    {
        title: "Voice Assistant",
        path: "/voice",
        icon: Mic,
        description: "Speak naturally with StayPilot AI"
    },
    {
        title: "Reservations",
        path: "/reservations",
        icon: CalendarDays,
        description: "View and manage your hotel bookings"
    },
    {
        title: "Guest Services",
        path: "/guest-services",
        icon: ConciergeBell,
        description: "Request assistance during your stay"
    },
    {
        title: "Preferences",
        path: "/preferences",
        icon: Settings,
        description: "Personalize your hotel experience"
    }
]