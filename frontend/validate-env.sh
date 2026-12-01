#!/bin/sh

set -eu

if [ -z "${DEMO_API_KEY:-}" ]; then

    echo "ERROR: DEMO_API_KEY is required." >&2

    exit 1

fi

if [ -z "${BACKEND_URL:-}" ]; then

    echo "ERROR: BACKEND_URL is required." >&2

    exit 1

fi

case "$DEMO_API_KEY" in

    *[!A-Za-z0-9_.~-]*)

        echo "ERROR: Unsupported API key characters." >&2

        exit 1

        ;;

esac

echo "StayPilot runtime configuration validated."