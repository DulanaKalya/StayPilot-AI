import { Badge } from "@/components/ui/badge"
import { cn } from "@/lib/utils"


// Token-based so each status adapts to light and dark mode.
const statusStyles: Record<string, string> = {

    confirmed:
        "border-success/25 bg-success/10 text-success",

    checked_in:
        "border-info/25 bg-info/10 text-info",

    checked_out:
        "border-border bg-muted text-muted-foreground",

    pending:
        "border-warning/25 bg-warning/10 text-warning",

    in_progress:
        "border-info/25 bg-info/10 text-info",

    completed:
        "border-success/25 bg-success/10 text-success",

    cancelled:
        "border-destructive/25 bg-destructive/10 text-destructive"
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
