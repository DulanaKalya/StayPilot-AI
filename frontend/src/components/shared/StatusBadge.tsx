import { Badge } from "@/components/ui/badge"
import { cn } from "@/lib/utils"


const statusStyles: Record<string, string> = {

    confirmed:
        "border-green-200 bg-green-50 text-green-700",

    checked_in:
        "border-blue-200 bg-blue-50 text-blue-700",

    checked_out:
        "border-slate-200 bg-slate-50 text-slate-700",

    pending:
        "border-amber-200 bg-amber-50 text-amber-700",

    in_progress:
        "border-blue-200 bg-blue-50 text-blue-700",

    completed:
        "border-green-200 bg-green-50 text-green-700",

    cancelled:
        "border-red-200 bg-red-50 text-red-700"
}


export function StatusBadge({
    status
}: {
    status: string
}) {

    return (

        <Badge
            variant="outline"
            className={cn(
                "capitalize",
                statusStyles[status]
            )}
        >

            {status.replaceAll("_", " ")}

        </Badge>
    )
}
