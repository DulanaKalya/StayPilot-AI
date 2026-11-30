import { useState } from "react"

import { useQuery } from "@tanstack/react-query"

import { Link } from "react-router"

import {
    ConciergeBell,
    Utensils,
    Car,
    Wrench,
    Sparkles,
    RefreshCw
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
    getServiceRequests
} from "@/features/guest-services/api/serviceApi"

import type {
    ServiceStatus
} from "@/features/guest-services/types/service.types"


const serviceIcons = {

    housekeeping: Sparkles,

    room_service: Utensils,

    amenities: ConciergeBell,

    transport: Car,

    maintenance: Wrench,

    other: ConciergeBell
}


type Filter = "all" | ServiceStatus


const filters: Filter[] = [

    "all",

    "pending",

    "in_progress",

    "completed",

    "cancelled"
]


export function GuestServicesPage() {

    const [filter, setFilter] =
        useState<Filter>("all")

    const query = useQuery({

        queryKey: ["guest-services"],

        queryFn: getServiceRequests,

        refetchOnMount: "always"
    })

    const requests =
        query.data?.requests ?? []

    const filtered = requests.filter(

        (request) =>
            filter === "all" ||
            request.status === filter
    )


    return (

        <div className="space-y-6">

            <header className="flex flex-wrap items-center justify-between gap-4">

                <div>

                    <h1 className="text-3xl font-semibold">
                        Guest services
                    </h1>

                    <p className="mt-2 text-muted-foreground">
                        Track your hotel service requests.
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

            <section className="relative overflow-hidden rounded-2xl bg-slate-900 p-6 text-white shadow-xl shadow-slate-900/15 sm:p-8">

                <img
                    src="/images/guest-services-pool.jpg"
                    alt=""
                    className="pointer-events-none absolute inset-0 h-full w-full object-cover object-[50%_72%]"
                />

                <div className="pointer-events-none absolute inset-0 bg-gradient-to-r from-slate-950/90 via-slate-950/65 to-slate-950/20" />

                <div className="relative">


                <h2 className="text-xl font-semibold">
                    How can we make your stay better?
                </h2>

                <p className="mt-2 text-sm opacity-80">
                    Request housekeeping, room service,
                    transportation or other assistance.
                </p>

                <Link
                    to="/chat"
                    className="mt-5 inline-flex rounded-lg bg-white px-4 py-2 text-sm font-medium text-brand-deep shadow-sm transition-colors hover:bg-white/90"
                >

                    Request a service

                </Link>

                </div>

            </section>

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

                    <div className="grid grid-cols-2 gap-4 sm:grid-cols-3">

                        {[
                            {
                                label: "Total requests",
                                count: requests.length
                            },
                            {
                                label: "Pending",
                                count: requests.filter(
                                    (r) => r.status === "pending"
                                ).length
                            },
                            {
                                label: "Completed",
                                count: requests.filter(
                                    (r) => r.status === "completed"
                                ).length
                            }
                        ].map((item) => (

                            <Card key={item.label}>

                                <CardContent>

                                    <p className="text-sm text-muted-foreground">
                                        {item.label}
                                    </p>

                                    <p className="mt-2 text-3xl font-semibold text-foreground">
                                        {item.count}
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
                                className="capitalize"
                                onClick={() => setFilter(item)}
                            >

                                {item.replaceAll("_", " ")}

                            </Button>

                        ))}

                    </div>

                    {filtered.length === 0 && (

                        <DashboardEmpty
                            message="No service requests match this filter."
                        />

                    )}

                    <div className="space-y-4">

                        {filtered.map((request) => {

                            const Icon =
                                serviceIcons[
                                    request.service_type as
                                    keyof typeof serviceIcons
                                ] ?? ConciergeBell

                            return (

                                <Card key={request.request_id}>

                                    <CardContent className="space-y-4">

                                        <div className="flex items-start gap-4">

                                            <div className="rounded-xl bg-secondary p-3">
                                                <Icon className="h-6 w-6 text-primary" />
                                            </div>

                                            <div className="min-w-0 flex-1">

                                                <h2 className="font-semibold capitalize">

                                                    {request.service_type.replaceAll("_", " ")}

                                                </h2>

                                                <p className="mt-2 break-words text-sm text-muted-foreground">

                                                    {request.description}

                                                </p>

                                            </div>

                                            <StatusBadge
                                                status={request.status}
                                            />

                                        </div>

                                        <div className="space-y-2 border-t pt-4 text-xs text-muted-foreground">

                                            <p className="break-all">
                                                Request ID: {request.request_id}
                                            </p>

                                            <p>

                                                Submitted:{" "}

                                                {new Date(
                                                    request.created_at
                                                ).toLocaleString()}

                                            </p>

                                        </div>

                                    </CardContent>

                                </Card>

                            )
                        })}

                    </div>

                </>

            )}

        </div>
    )
}
