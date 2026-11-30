import { useState } from "react"

import {
    CalendarCheck,
    CalendarX,
    ConciergeBell,
    ShieldCheck,
    Clock3,
    Check,
    X,
    Loader2
} from "lucide-react"

import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"

import {
    Card,
    CardContent,
    CardHeader,
    CardTitle,
    CardDescription,
    CardFooter
} from "@/components/ui/card"

import { Separator } from "@/components/ui/separator"

import type {
    ActionName,
    ConfirmationDetails
} from "../types/chat.types"


const actionConfig = {

    create_reservation: {

        title: "Reservation proposal",

        description: "Review your booking details.",

        approveLabel: "Confirm booking",

        icon: CalendarCheck
    },

    cancel_reservation: {

        title: "Reservation cancellation",

        description: "Review the reservation to cancel.",

        approveLabel: "Confirm cancellation",

        icon: CalendarX
    },

    create_service_request: {

        title: "Guest service request",

        description: "Review your requested service.",

        approveLabel: "Confirm request",

        icon: ConciergeBell
    },

    cancel_service_request: {

        title: "Service request cancellation",

        description: "Review the service request to cancel.",

        approveLabel: "Confirm cancellation",

        icon: X
    }

} satisfies Record<
    ActionName,
    {
        title: string
        description: string
        approveLabel: string
        icon: typeof CalendarCheck
    }
>


interface ConfirmationCardProps {

    confirmation: ConfirmationDetails

    onDecision: (
        actionId: string,
        approved: boolean
    ) => Promise<void>

    isConfirming: boolean

    disabled: boolean
}


export function ConfirmationCard({

    confirmation,

    onDecision,

    isConfirming,

    disabled

}: ConfirmationCardProps) {

    const [selectedDecision, setSelectedDecision] =
        useState<boolean | null>(null)

    const config =
        actionConfig[confirmation.action]

    const Icon = config.icon


    async function handleDecision(
        approved: boolean
    ) {

        if (disabled || isConfirming) {
            return
        }

        setSelectedDecision(approved)

        try {

            await onDecision(
                confirmation.action_id,
                approved
            )

        } finally {

            setSelectedDecision(null)
        }
    }


    return (

        <Card className="w-full max-w-xl gap-4 border-primary/25 shadow-sm">

            <CardHeader>

                <div className="flex flex-wrap items-start justify-between gap-3">

                    <div className="flex items-center gap-3">

                        <div className="rounded-xl bg-secondary p-3">

                            <Icon className="h-6 w-6 text-primary" />

                        </div>

                        <div>

                            <CardTitle>

                                {config.title}

                            </CardTitle>

                            <CardDescription className="mt-1">

                                {config.description}

                            </CardDescription>

                        </div>

                    </div>

                    <Badge
                        variant="outline"
                        className="border-warning/25 bg-warning/10 text-warning"
                    >

                        <Clock3 className="h-3 w-3" />

                        Pending approval

                    </Badge>

                </div>

            </CardHeader>

            <CardContent className="space-y-4">

                <Separator />

                <div className="rounded-xl bg-muted/50 p-4">

                    <p className="whitespace-pre-wrap break-words text-sm leading-relaxed">

                        {confirmation.summary}

                    </p>

                </div>

                <div className="flex items-start gap-2 text-xs leading-relaxed text-muted-foreground">

                    <ShieldCheck className="h-4 w-4 shrink-0 text-primary" />

                    <p>

                        Your explicit approval is required.
                        This proposed operation has not
                        been executed by this card.

                    </p>

                </div>

            </CardContent>

            <CardFooter className="grid grid-cols-1 gap-3 sm:grid-cols-2">

                <Button

                    variant="outline"

                    disabled={disabled || isConfirming}

                    onClick={() => {
                        void handleDecision(false)
                    }}
                >

                    {isConfirming &&
                        selectedDecision === false ? (

                        <Loader2 className="h-4 w-4 animate-spin" />

                    ) : (

                        <X className="h-4 w-4" />

                    )}

                    {isConfirming &&
                        selectedDecision === false

                        ? "Rejecting..."

                        : "Reject"
                    }

                </Button>

                <Button

                    disabled={disabled || isConfirming}

                    onClick={() => {
                        void handleDecision(true)
                    }}
                >

                    {isConfirming &&
                        selectedDecision === true ? (

                        <Loader2 className="h-4 w-4 animate-spin" />

                    ) : (

                        <Check className="h-4 w-4" />

                    )}

                    {isConfirming &&
                        selectedDecision === true

                        ? "Processing..."

                        : config.approveLabel
                    }

                </Button>

            </CardFooter>

        </Card>
    )
}
