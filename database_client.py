"""Database connection functions."""

import mysql.connector
import json


def connect_to_database():
    """Connect to the Pokémon database."""

    with open("secrets.json", "r") as file:
        secrets = json.load(file)

    credentials = secrets["mysqlCredentials"]

    conn = mysql.connector.connect(
        host=credentials["host"],
        port=credentials["port"],
        user=credentials["user"],
        password=credentials["password"],
        database=credentials["database"],
        unix_socket="/var/run/mysqld/mysqld.sock"
    )

    return conn
