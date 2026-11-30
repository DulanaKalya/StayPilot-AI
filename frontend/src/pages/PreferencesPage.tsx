import { useQuery } from "@tanstack/react-query"

import { Link } from "react-router"

import {
    UserRound,
    BedDouble,
    Utensils,
    Building2,
    Languages,
    Brain,
    RefreshCw
} from "lucide-react"

import { Button } from "@/components/ui/button"

import {
    Card,
    CardContent,
    CardHeader,
    CardTitle
} from "@/components/ui/card"

import {
    DashboardLoading,
    DashboardError
} from "@/components/shared/DashboardStates"

import {
    getGuestProfile,
    getGuestPreferences
} from "@/features/preferences/api/guestApi"


const preferenceConfig = [

    {
        key: "preferred_room_type",
        label: "Preferred room category",
        icon: BedDouble
    },

    {
        key: "preferred_meal_type",
        label: "Meal preference",
        icon: Utensils
    },

    {
        key: "preferred_floor",
        label: "Preferred floor",
        icon: Building2
    },

    {
        key: "preferred_language",
        label: "Preferred language",
        icon: Languages
    }
]


export function PreferencesPage() {

    const profileQuery = useQuery({

        queryKey: ["guest-profile"],

        queryFn: getGuestProfile
    })

    const preferencesQuery = useQuery({

        queryKey: ["preferences"],

        queryFn: getGuestPreferences,

        refetchOnMount: "always"
    })

    const preferences =
        preferencesQuery.data?.preferences ?? {}

    const profile =
        profileQuery.data


    return (

        <div className="space-y-6">

            <header className="flex flex-wrap items-center justify-between gap-4">

                <div>

                    <h1 className="text-3xl font-semibold">
                        My preferences
                    </h1>

                    <p className="mt-2 text-muted-foreground">
                        Personalize your hotel experience.
                    </p>

                </div>

                <Button
                    variant="outline"
                    disabled={
                        profileQuery.isFetching ||
                        preferencesQuery.isFetching
                    }
                    onClick={() => {

                        void profileQuery.refetch()

                        void preferencesQuery.refetch()

                    }}
                >

                    <RefreshCw className="h-4 w-4" />

                    Refresh

                </Button>

            </header>

            {profileQuery.isPending ? (

                <DashboardLoading />

            ) : profileQuery.isError ? (

                <DashboardError
                    error={profileQuery.error}
                    onRetry={() => {
                        void profileQuery.refetch()
                    }}
                />

            ) : profile && (

                <Card>

                    <CardContent className="flex flex-wrap items-center gap-5">

                        <div className="rounded-full bg-secondary p-5">

                            <UserRound className="h-10 w-10 text-primary" />

                        </div>

                        <div className="min-w-0 space-y-2">

                            <h2 className="text-xl font-semibold">
                                {profile.full_name}
                            </h2>

                            <p className="break-all text-sm text-muted-foreground">
                                {profile.email}
                            </p>

                            <p className="text-sm text-muted-foreground">
                                {profile.phone ?? "Phone not provided"}
                            </p>

                        </div>

                    </CardContent>

                </Card>

            )}

            <Card className="border-primary/20">

                <CardHeader>

                    <CardTitle className="flex items-center gap-2">

                        <Brain className="h-5 w-5 text-primary" />

                        AI long-term memory

                    </CardTitle>

                </CardHeader>

                <CardContent className="space-y-3">

                    <p className="text-sm leading-relaxed text-muted-foreground">

                        StayPilot AI remembers your supported
                        preferences across conversations to
                        provide more personalized assistance.

                    </p>

                    <p className="text-sm text-muted-foreground">

                        You can update or remove these preferences
                        by talking to your AI concierge.

                    </p>

                </CardContent>

            </Card>

            {preferencesQuery.isPending ? (

                <DashboardLoading />

            ) : preferencesQuery.isError ? (

                <DashboardError
                    error={preferencesQuery.error}
                    onRetry={() => {
                        void preferencesQuery.refetch()
                    }}
                />

            ) : (

                <div className="grid gap-4 sm:grid-cols-2">

                    {preferenceConfig.map((item) => {

                        const Icon = item.icon

                        const value =
                            preferences[item.key]

                        return (

                            <Card key={item.key}>

                                <CardContent className="flex items-center gap-4">

                                    <div className="rounded-xl bg-secondary p-3">

                                        <Icon className="h-6 w-6 text-primary" />

                                    </div>

                                    <div>

                                        <p className="text-sm text-muted-foreground">
                                            {item.label}
                                        </p>

                                        {value ? (

                                            <p className="mt-1 font-semibold capitalize">
                                                {value.replaceAll("_", " ")}
                                            </p>

                                        ) : (

                                            <p className="mt-1 text-sm italic text-muted-foreground">
                                                Not specified
                                            </p>

                                        )}

                                    </div>

                                </CardContent>

                            </Card>

                        )
                    })}

                </div>

            )}

            <Link
                to="/chat"
                className="inline-flex rounded-lg bg-primary px-5 py-3 text-sm font-medium text-primary-foreground"
            >

                Update preferences with AI

            </Link>

        </div>
    )
}
