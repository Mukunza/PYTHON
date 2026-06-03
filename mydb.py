import psycopg2
from config import DB_HOST, DB_NAME, DB_USER, DB_PASSWORD, DB_PORT
# connecting to the PostgreSQL database

def get_connection():
    con = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,  
    )
    return con  

con = get_connection()
cur = con.cursor()

# cursor to connect the db and execute sql commands
cur = con.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR (100) NOT NULL,
            city VARCHAR (80),
            score NUMERIC (4,2))

''')
#save changes
con.commit()

#closing the cursor
cur.close()

#closing the connection
con.close()
