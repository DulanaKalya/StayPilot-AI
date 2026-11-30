from src.infrastructure.observability import (
    get_langfuse_client
)


def main():

    client = get_langfuse_client()

    if client is None:

        raise RuntimeError(
            "Langfuse is disabled or not configured."
        )

    try:

        if not client.auth_check():

            raise RuntimeError(
                "Langfuse authentication failed."
            )

        print("PASS: Langfuse authentication.")

        with client.start_as_current_observation(

            name="staypilot-connectivity-test",

            as_type="span"

        ) as span:

            span.update(
                input={
                    "test": "connection"
                },

                output={
                    "status": "success"
                }
            )

            trace_id = client.get_current_trace_id()

            print(f"Trace ID: {trace_id}")

        client.flush()

        print("PASS: Test trace submitted.")

    finally:

        client.shutdown()


if __name__ == "__main__":
    main()