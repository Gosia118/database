import sqlite3

def create_connection(db_file):

   conn = None
   try:
       conn = sqlite3.connect(db_file)
       return conn
   except sqlite3.Error as e:
       print(e)
   return conn


def select_all(conn, table):
   
   cur = conn.cursor()
   cur.execute(f'SELECT * FROM "{table}"')
   rows = cur.fetchall()

   return rows

def select_where(conn, column1, column2, table, **query):

   cur = conn.cursor()
   qs = []
   values = ()
   for k, v in query.items():
       qs.append(f"{k}=?")
       values += (v,)
   q = " AND ".join(qs)
   cur.execute(f"SELECT {column1}, {column2} FROM {table} WHERE {q}", values)
   rows = cur.fetchall()
   return rows

if __name__ == "__main__":
    
   conn = create_connection("new_database.db")

   select_1 = select_all(conn, "best_actor")
   select_2 = select_where(conn, 'firstname', 'lastname', "best_director", gender="female")

   print(select_1)
   print(select_2)
   conn.commit()
