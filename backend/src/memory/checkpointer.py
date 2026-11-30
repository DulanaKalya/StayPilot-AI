from psycopg import Connection
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from sqlalchemy.engine import make_url

from src.infrastructure.config import settings


def get_checkpoint_db_url() -> str:

    database_url = make_url(
        settings.database_url.get_secret_value()
    )

    return database_url.set(
        drivername="postgresql"
    ).render_as_string(
        hide_password=False
    )


def configure_connection(conn: Connection):

    conn.execute(
        "SET search_path TO staypilot_checkpoints, pg_catalog"
    )


def create_checkpoint_pool() -> ConnectionPool:

    return ConnectionPool(

        conninfo=get_checkpoint_db_url(),

        min_size=1,

        max_size=2,

        open=False,

        timeout=30,

        configure=configure_connection,

        kwargs={
            "autocommit": True,

            "row_factory": dict_row,

            "prepare_threshold": 0,

            "connect_timeout": 10
        }
    )
