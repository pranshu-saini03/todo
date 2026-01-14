import psycopg2

host_name = 'localhost'
database_name = 'project_1'
user_name = 'postgres'
pwd = '@Pranshu'
port_id = 1300

def get_connection():
    return psycopg2.connect(
        host=host_name,
        dbname=database_name,
        user=user_name,
        password=pwd,
        port=port_id
    )
