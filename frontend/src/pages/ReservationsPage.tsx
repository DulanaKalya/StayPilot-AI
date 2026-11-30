import { useState } from "react"

import { useQuery } from "@tanstack/react-query"

import { Link } from "react-router"

import {
    CalendarDays,
    BedDouble,
    RefreshCw,
    MessageSquare
} from "lucide-react"

import { Button } from "@/components/ui/button"

import {
    Card,
    CardContent
} from "@/components/ui/card"

import {
    DashboardLoading,
    DashboardError,
    DashboardEmpty
} from "@/components/shared/DashboardStates"

import { StatusBadge } from "@/components/shared/StatusBadge"

import {
    getReservations
} from "@/features/reservations/api/reservationApi"

import type {
    ReservationStatus
} from "@/features/reservations/types/reservation.types"


type Filter = "all" | ReservationStatus


const filters: Filter[] = [
    "all",
    "confirmed",
    "checked_in",
    "checked_out",
    "cancelled"
]


export function ReservationsPage() {

    const [filter, setFilter] =
        useState<Filter>("all")

    const query = useQuery({

        queryKey: ["reservations"],

        queryFn: getReservations,

        // Voice bookings bypass the chat cache invalidation,
        // so always refetch when the page is opened.
        refetchOnMount: "always"
    })

    const reservations =
        query.data?.reservations ?? []

    const filtered = reservations.filter(

        (reservation) =>
            filter === "all" ||
            reservation.status === filter
    )

    const statistics = [

        {
            label: "Total reservations",
            value: reservations.length
        },

        {
            label: "Confirmed",
            value: reservations.filter(
                (r) => r.status === "confirmed"
            ).length
        },

        {
            label: "Checked in",
            value: reservations.filter(
                (r) => r.status === "checked_in"
            ).length
        },

        {
            label: "Completed",
            value: reservations.filter(
                (r) => r.status === "checked_out"
            ).length
        }
    ]


    return (

        <div className="space-y-6">

            <header className="flex flex-wrap items-center justify-between gap-4">

                <div>

                    <h1 className="text-3xl font-semibold">
                        My reservations
                    </h1>

                    <p className="mt-2 text-muted-foreground">
                        View and manage your hotel stays.
                    </p>

                </div>

                <Button
                    variant="outline"
                    disabled={query.isFetching}
                    onClick={() => {
                        void query.refetch()
                    }}
                >

                    <RefreshCw className={
                        query.isFetching
                            ? "h-4 w-4 animate-spin"
                            : "h-4 w-4"
                    } />

                    Refresh

                </Button>

            </header>

            {query.isPending ? (

                <DashboardLoading />

            ) : query.isError ? (

                <DashboardError
                    error={query.error}
                    onRetry={() => {
                        void query.refetch()
                    }}
                />

            ) : (

                <>

                    <div className="grid grid-cols-2 gap-4 xl:grid-cols-4">

                        {statistics.map((stat) => (

                            <Card key={stat.label}>

                                <CardContent>

                                    <p className="text-sm text-muted-foreground">
                                        {stat.label}
                                    </p>

                                    <p className="mt-2 text-3xl font-semibold text-foreground">
                                        {stat.value}
                                    </p>

                                </CardContent>

                            </Card>

                        ))}

                    </div>

                    <div className="flex flex-wrap gap-2">

                        {filters.map((item) => (

                            <Button
                                key={item}
                                size="sm"
                                variant={
                                    filter === item
                                        ? "default"
                                        : "outline"
                                }
                                onClick={() => setFilter(item)}
                                className="capitalize"
                            >

                                {item.replaceAll("_", " ")}

                            </Button>

                        ))}

                    </div>

                    {filtered.length === 0 && (

                        <DashboardEmpty
                            message="No reservations match this filter."
                        />

                    )}

                    <div className="grid gap-4 xl:grid-cols-2">

                        {filtered.map((reservation) => (

                            <Card key={reservation.reservation_id}>

                                <CardContent className="space-y-5">

                                    <div className="flex flex-wrap items-center justify-between gap-3">

                                        <div className="flex items-center gap-3">

                                            <div className="rounded-xl bg-secondary p-3">
                                                <BedDouble className="h-6 w-6 text-primary" />
                                            </div>

                                            <div>

                                                <h2 className="font-semibold">
                                                    Hotel reservation
                                                </h2>

                                                <p className="text-sm text-muted-foreground">
                                                    {reservation.booking_reference}
                                                </p>

                                            </div>

                                        </div>

                                        <StatusBadge status={reservation.status} />

                                    </div>

                                    <div className="grid grid-cols-2 gap-4 border-t pt-4">

                                        <div>

                                            <p className="text-xs text-muted-foreground">
                                                Check-in
                                            </p>

                                            <p className="mt-1 font-medium">
                                                {reservation.check_in}
                                            </p>

                                        </div>

                                        <div>

                                            <p className="text-xs text-muted-foreground">
                                                Check-out
                                            </p>

                                            <p className="mt-1 font-medium">
                                                {reservation.check_out}
                                            </p>

                                        </div>

                                    </div>

                                    <div className="flex items-center justify-between border-t pt-4">

                                        <span className="text-sm text-muted-foreground">
                                            Total booking price
                                        </span>

                                        <span className="text-xl font-semibold text-foreground">

                                            {reservation.currency}{" "}

                                            {Number(
                                                reservation.total_price
                                            ).toFixed(2)}

                                        </span>

                                    </div>

                                    {reservation.status === "confirmed" && (

                                        <p className="text-xs text-muted-foreground">

                                            To cancel this booking, provide
                                            its reference to the AI concierge.

                                        </p>

                                    )}

                                </CardContent>

                            </Card>

                        ))}

                    </div>

                </>

            )}

            <Card>

                <CardContent className="flex flex-wrap items-center justify-between gap-4">

                    <div className="flex items-center gap-3">

                        <CalendarDays className="h-7 w-7 text-primary" />

                        <div>

                            <p className="font-medium">
                                Need to make or manage a booking?
                            </p>

                            <p className="text-sm text-muted-foreground">
                                Our AI concierge can help.
                            </p>

                        </div>

                    </div>

                    <Link
                        to="/chat"
                        className="inline-flex items-center gap-2 rounded-lg bg-primary px-4 py-2 text-sm text-primary-foreground"
                    >

                        <MessageSquare className="h-4 w-4" />

                        Talk to concierge

                    </Link>

                </CardContent>

            </Card>

        </div>
    )
}
