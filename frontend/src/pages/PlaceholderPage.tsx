import type { LucideIcon } from "lucide-react"


interface PlaceholderPageProps {
    title: string
    description: string
    icon: LucideIcon
}


export function PlaceholderPage({
    title,
    description,
    icon: Icon
}: PlaceholderPageProps) {

    return (

        <div className="flex min-h-[60vh] flex-col items-center justify-center gap-4 rounded-2xl border bg-card p-8 text-center">

            <div className="rounded-2xl bg-secondary p-5">

                <Icon className="h-10 w-10 text-primary" />

            </div>

            <h1 className="text-2xl font-semibold">

                {title}

            </h1>

            <p className="max-w-md text-muted-foreground">

                {description}

            </p>

            <p className="text-sm text-muted-foreground">

                Feature integration coming soon.

            </p>

        </div>
    )
}
