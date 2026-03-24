import sqlite3
from sqlite3 import Error

def create_connection(db_file):

   conn = None
   try:
       conn = sqlite3.connect(db_file)
       return conn
   except Error as e:
       print(e)

   return conn

def execute_sql(conn, sql):

   try:
       c = conn.cursor()
       c.execute(sql)
   except Error as e:
       print(e)

if __name__ == "__main__":

   create_categories_sql = """
   -- category table
   CREATE TABLE IF NOT EXISTS categories (
      id integer PRIMARY KEY,
      category_name VARCHAR(100) NOT NULL
   );
   """

   create_best_picture_sql = """
   -- best_picture table
   CREATE TABLE IF NOT EXISTS best_picture (
      id integer PRIMARY KEY,
      category_id integer NOT NULL,
      title VARCHAR(120) NOT NULL,
      year INTEGER(4) NOT NULL,
      FOREIGN KEY (category_id) REFERENCES categories (id)
   );
   """

   create_best_director_sql = """
   -- best_director table
   CREATE TABLE IF NOT EXISTS best_director (
      id integer PRIMARY KEY,
      category_id integer NOT NULL,
      firstname VARCHAR(50) NOT NULL,
      lastname VARCHAR(50) NOT NULL,
      gender VARCHAR(10) NOT NULL,
      title VARCHAR(120) NOT NULL,
      year VARCHAR(4) NOT NULL,
      FOREIGN KEY (category_id) REFERENCES categories (id)
   );
   """
   create_best_actor_sql = """
   -- best_actor table
   CREATE TABLE IF NOT EXISTS best_actor (
      id integer PRIMARY KEY,
      category_id integer NOT NULL,
      firstname VARCHAR(50) NOT NULL,
      lastname VARCHAR(50) NOT NULL,
      title VARCHAR(120) NOT NULL,
      year VARCHAR(4) NOT NULL,
      FOREIGN KEY (category_id) REFERENCES categories (id)
   );
   """

   db_file = "new_database.db"

   conn = create_connection(db_file)
   if conn is not None:
       execute_sql(conn, create_categories_sql)
       execute_sql(conn, create_best_picture_sql)
       execute_sql(conn, create_best_director_sql)
       execute_sql(conn, create_best_actor_sql)
       conn.close()