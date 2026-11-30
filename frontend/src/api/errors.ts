import axios from "axios"


export function getApiErrorMessage(
    error: unknown
): string {

    if (!axios.isAxiosError(error)) {
        return "An unexpected error occurred."
    }

    if (
        error.code === "ECONNABORTED" ||
        error.code === "ETIMEDOUT"
    ) {
        return (
            "The request timed out. " +
            "Its outcome could not be verified."
        )
    }

    if (!error.response) {
        return "Unable to connect to StayPilot AI."
    }

    switch (error.response.status) {

        case 401:
        case 403:
            return "Unable to authenticate the request."

        case 404:
            return "The requested resource was not found."

        case 409:
            return (
                "The conversation or operation " +
                "is no longer in the expected state."
            )

        case 422:
            return "Please check the submitted information."

        case 429:
            return "Too many requests. Please try again later."

        case 502:
        case 503:
            return "The AI service is temporarily unavailable."

        default:
            return "Unable to verify the request result."
    }
}