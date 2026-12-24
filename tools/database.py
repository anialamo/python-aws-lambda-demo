import pymysql
from tools.credentials import get_db_credentials

def get_connection():
    credentials = get_db_credentials()

    connection = pymysql.connect(
        host=credentials["host"],
        user=credentials["username"],
        password=credentials["password"],
        database=credentials["dbname"],
        port=int(credentials["port"]),
        connect_timeout=5,
        # PyMSQL returns each row as a tuple.
        # With DictCursor returns a Dictionary.
        cursorclass=pymysql.cursors.DictCursor
    )

    return connection
