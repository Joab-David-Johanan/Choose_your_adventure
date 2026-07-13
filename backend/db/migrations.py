from sqlalchemy import inspect, text

from db.database import engine


def column_exists(table_name: str, column_name: str) -> bool:
    inspector = inspect(engine)
    columns = inspector.get_columns(table_name)
    return any(column["name"] == column_name for column in columns)


def add_column_if_missing(table_name: str, column_name: str, column_sql: str) -> None:
    if column_exists(table_name, column_name):
        return

    with engine.begin() as connection:
        connection.execute(text(f"ALTER TABLE {table_name} ADD COLUMN {column_sql}"))


def run_startup_migrations() -> None:
    add_column_if_missing(
        table_name="story_jobs",
        column_name="completed_at",
        column_sql="completed_at DATETIME",
    )
