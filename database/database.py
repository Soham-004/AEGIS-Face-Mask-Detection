import sqlite3
import os

from flask import current_app


def initialize_database(app):

    database_path = app.config["DATABASE_PATH"]

    os.makedirs(
        os.path.dirname(database_path),
        exist_ok=True
    )

    connection = sqlite3.connect(database_path)

    connection.close()



def get_connection():

    database_path = current_app.config["DATABASE_PATH"]

    connection = sqlite3.connect(database_path)

    connection.row_factory = sqlite3.Row

    return connection