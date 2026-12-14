"""Database: a small class that wraps Python's built-in sqlite3. Every route uses it like this:

    from db import get_db
    db = get_db()
    photos = db.query("SELECT * FROM pic WHERE u_ID = ? ORDER BY p_Upload DESC", [user_id])
    user   = db.query_one("SELECT * FROM user WHERE u_Email = ?", [email])
    new_id = db.insert("INSERT INTO comment (c_Text, p_ID, u_ID) VALUES (?, ?, ?)", [text, pic_id, user_id])
    db.execute("UPDATE pic SET p_Likes = p_Likes + 1 WHERE p_ID = ?", [pic_id])

Every method takes the SQL with ? placeholders and a list of values, so every query is a
prepared statement. Never build SQL by adding strings together.
Rows come back as dictionaries: user["u_FName"].
"""
from __future__ import annotations

import sqlite3
from datetime import datetime
from pathlib import Path

import click
from flask import current_app, g


# TIMESTAMP columns come back as Python datetimes, so templates can use .strftime().
sqlite3.register_converter("TIMESTAMP", lambda value: datetime.fromisoformat(value.decode()))


class Database:
    def __init__(self, path: str):
        self.conn = sqlite3.connect(path, detect_types=sqlite3.PARSE_DECLTYPES)
        self.conn.row_factory = _dict_row
        self.conn.execute("PRAGMA foreign_keys = ON")   # makes ON DELETE CASCADE work

    def query(self, sql: str, params=()) -> list[dict]:
        """Runs a SELECT and returns all rows."""
        return self.conn.execute(sql, params).fetchall()

    def query_one(self, sql: str, params=()) -> dict | None:
        """Runs a SELECT and returns the first row, or None."""
        return self.conn.execute(sql, params).fetchone()

    def insert(self, sql: str, params=()) -> int:
        """Runs an INSERT, saves it, and returns the new row's id."""
        cur = self.conn.execute(sql, params)
        self.conn.commit()
        return cur.lastrowid

    def execute(self, sql: str, params=()) -> int:
        """Runs an UPDATE or DELETE, saves it, and returns how many rows changed."""
        cur = self.conn.execute(sql, params)
        self.conn.commit()
        return cur.rowcount

    def close(self):
        self.conn.close()


def _dict_row(cursor, row):
    return {col[0]: value for col, value in zip(cursor.description, row)}


def get_db() -> Database:
    """The Database for this request. Opened the first time a route asks, closed after."""
    if "db" not in g:
        g.db = Database(current_app.config["DATABASE"])
    return g.db


def close_db(exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Creates (or re-creates) the database from schema.sql."""
    Path(current_app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    db = Database(current_app.config["DATABASE"])
    db.conn.executescript(Path(current_app.root_path, "schema.sql").read_text(encoding="utf-8"))
    db.conn.commit()
    db.close()


@click.command("init-db")
def init_db_command():
    """flask --app app init-db : delete the database and rebuild it from schema.sql."""
    init_db()
    click.echo("Database created from schema.sql.")


@click.command("sql")
@click.argument("statement")
def sql_command(statement):
    """flask --app app sql "SELECT * FROM user" : run one SQL statement and print the result."""
    db = Database(current_app.config["DATABASE"])
    cur = db.conn.execute(statement)
    db.conn.commit()
    if cur.description:
        for row in cur.fetchall():
            click.echo(row)
    else:
        click.echo(f"{cur.rowcount} row(s) changed.")
    db.close()


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
    app.cli.add_command(sql_command)
    # First run: build the database automatically if it doesn't exist yet.
    if not Path(app.config["DATABASE"]).exists():
        with app.app_context():
            init_db()
