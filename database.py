import sqlite3

import pandas as pd


def database_create(database_name, table_name, columns):
    conn = sqlite3.connect(f"{database_name}.db")
    cursor = conn.cursor()

    column_definitions = []

    for column_name, data_type in columns:
        column_definitions.append(f"{column_name} {data_type}")
    column_string = ", ".join(column_definitions)

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            id INTEGER PRIMARY KEY,
            {column_string}
        )
        """)

    conn.commit()
    conn.close()


def add_transaction(database_name, table_name, type, category, amount, date):
    conn = sqlite3.connect(f"{database_name}.db")
    cursor = conn.cursor()

    cursor.execute(
        f"""
        INSERT INTO {table_name} (type, category, amount, date)
        VALUES (?, ?, ?, ?)
        """,
        (type, category, amount, date),
    )

    conn.commit()
    conn.close()


def remove_transaction(database_name, table_name, transaction_id):
    conn = sqlite3.connect(f"{database_name}.db")
    cursor = conn.cursor()

    cursor.execute(
        f"""
        DELETE FROM {table_name}
        WHERE id = ?
        """,
        (transaction_id,),
    )

    conn.commit()
    conn.close()


def get_transactions(database_name, table_name):
    conn = sqlite3.connect(f"{database_name}.db")

    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)

    conn.close()

    return df


def add_category(database_name, table_name, category):
    conn = sqlite3.connect(f"{database_name}.db")
    cursor = conn.cursor()

    cursor.execute(
        f"""
        INSERT INTO {table_name} (category)
        VALUES (?)
        """,
        (category,),
    )
    conn.commit()
    conn.close()


def get_categories(database_name, table_name):
    conn = sqlite3.connect(f"{database_name}.db")

    df = pd.read_sql_query(f"SELECT category FROM {table_name}", conn)

    conn.close()

    return df


def add_budget(database_name, table_name, category, amount):
    conn = sqlite3.connect(f"{database_name}.db")
    cursor = conn.cursor()

    cursor.execute(
        f"""
        INSERT INTO {table_name} (category, amount)
        VALUES (?, ?)
        """,
        (category, amount),
    )
    conn.commit()
    conn.close()


def get_budgets(database_name, table_name):
    conn = sqlite3.connect(f"{database_name}.db")

    df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)

    conn.close()

    return df
