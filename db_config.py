
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Prakash@624",
        database="employee_portal"
    )


from db_config import get_db_connection
