import psycopg

from psycopg.rows import dict_row

from langgraph.checkpoint.postgres import PostgresSaver

from src.memory.checkpointer import (
    get_checkpoint_db_url,
    configure_connection
)


def main():

    with psycopg.connect(

        get_checkpoint_db_url(),

        autocommit=True,

        row_factory=dict_row,

        prepare_threshold=0

    ) as conn:

        conn.execute(
            """
            CREATE SCHEMA IF NOT EXISTS
            staypilot_checkpoints
            """
        )

        conn.execute(
            """
            REVOKE ALL ON SCHEMA staypilot_checkpoints
            FROM PUBLIC, anon, authenticated
            """
        )

        configure_connection(conn)

        checkpointer = PostgresSaver(conn)

        checkpointer.setup()

        print(
            "PostgreSQL checkpointer initialized successfully."
        )


if __name__ == "__main__":
    main()