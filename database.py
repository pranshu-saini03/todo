import psycopg2
import pandas as pd

host_name = 'localhost'
database_name = 'project_1'
user_name = 'postgres'
pwd = '@Pranshu'
port_id = 1300

df = pd.DataFrame({
    "username": ['pranshu', 'jayant'],
    "password": ['123', '1234']
})

try:
    with psycopg2.connect(
        host=host_name,
        dbname=database_name,
        user=user_name,
        password=pwd,
        port=port_id
    ) as conn:

        with conn.cursor() as cur:

            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    username VARCHAR(50),
                    password VARCHAR(50)
                );
            """)

            cur.execute("""
                CREATE TABLE IF NOT EXISTS todos (
                    id SERIAL PRIMARY KEY,
                    task VARCHAR(100),
                    completed BOOLEAN DEFAULT FALSE,
                    user_id INT REFERENCES users(id)
                );
            """)

            for _, row in df.iterrows():
                   cur.execute("""INSERT INTO users (username, password)
                               VALUES (%s, %s) ON CONFLICT (username) DO NOTHING
                               """,(row['username'], row['password'])
)


except Exception as e:
    print("Error:", e)
