import psycopg2
def get_db_connection():
    connection=psycopg2.connect(
    dbname="auth_system_db",
    user="auth_user",
    host="localhost",
    password="sakshisingh@12",
    port=5432
    )
    return connection