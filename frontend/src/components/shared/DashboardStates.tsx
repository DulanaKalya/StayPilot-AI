import {
    AlertCircle,
    Inbox,
    RefreshCw
} from "lucide-react"

import { Button } from "@/components/ui/button"
import { Skeleton } from "@/components/ui/skeleton"

import { getApiErrorMessage } from "@/api/errors"


export function DashboardLoading() {

    return (

        <div
            aria-busy="true"
            className="space-y-4"
        >

            {[1, 2, 3].map((item) => (

                <Skeleton
                    key={item}
                    className="h-36 w-full rounded-xl"
                />

            ))}

        </div>
    )
}


export function DashboardError({
    error,
    onRetry
}: {
    error: unknown
    onRetry: () => void
}) {

    return (

        <div
            role="alert"
            className="space-y-4 rounded-xl border bg-card p-6"
        >

            <AlertCircle className="h-7 w-7 text-destructive" />

            <p className="font-medium">
                Unable to retrieve information
            </p>

            <p className="text-sm text-muted-foreground">
                {getApiErrorMessage(error)}
            </p>

            <Button
                variant="outline"
                onClick={onRetry}
            >

                <RefreshCw className="h-4 w-4" />

                Try again

            </Button>

        </div>
    )
}


export function DashboardEmpty({
    message
}: {
    message: string
}) {

    return (

        <div className="flex min-h-48 flex-col items-center justify-center gap-3 rounded-xl border bg-card p-8 text-center">

            <Inbox className="h-10 w-10 text-muted-foreground" />

            <p className="text-sm text-muted-foreground">
                {message}
            </p>

        </div>
    )
}
