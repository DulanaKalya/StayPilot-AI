import {
    BedDouble,
    Waves,
    Utensils,
    CalendarDays
} from "lucide-react"


const suggestions = [
    {
        icon: BedDouble,
        text: "What room categories do you offer?"
    },
    {
        icon: Waves,
        text: "What time does the swimming pool close?"
    },
    {
        icon: Utensils,
        text: "What are your breakfast options?"
    },
    {
        icon: CalendarDays,
        text: "How can I make a reservation?"
    }
]


interface ChatSuggestionsProps {

    onSelect: (message: string) => Promise<void>

    disabled: boolean
}


export function ChatSuggestions({
    onSelect,
    disabled
}: ChatSuggestionsProps) {

    return (

        <div className="grid gap-2 sm:grid-cols-2">

            {suggestions.map((suggestion) => {

                const Icon = suggestion.icon

                return (

                    <button
                        key={suggestion.text}

                        type="button"

                        disabled={disabled}

                        onClick={() => {
                            void onSelect(suggestion.text)
                        }}

                        className="flex items-center gap-3 rounded-xl border bg-card p-3 text-left text-sm transition-colors hover:bg-secondary disabled:opacity-50"
                    >

                        <Icon className="h-5 w-5 shrink-0 text-primary" />

                        {suggestion.text}

                    </button>
                )
            })}

        </div>
    )
}