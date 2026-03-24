import sqlite3

def create_connection(db_file):

   conn = None
   try:
       conn = sqlite3.connect(db_file)
       return conn
   except sqlite3.Error as e:
       print(e)
   return conn

def add_category(conn, list_category):

   sql = '''INSERT INTO categories(category_name) VALUES(?)'''
   cur = conn.cursor()
   cur.execute("PRAGMA foreign_keys = ON;")
   cur.executemany(sql, list_category)
   conn.commit()
   return cur.lastrowid

def add_best_picture(conn, list_best_picture):

   sql = '''INSERT INTO best_picture(category_id, title, year) VALUES(?,?,?)'''
   cur = conn.cursor()
   cur.execute("PRAGMA foreign_keys = ON;")
   cur.executemany(sql, list_best_picture)
   conn.commit()
   return cur.lastrowid

def add_best_director(conn, list_best_director):

   sql = '''INSERT INTO best_director(category_id, firstname, lastname, gender, title, year) VALUES(?,?,?,?,?,?)'''
   cur = conn.cursor()
   cur.execute("PRAGMA foreign_keys = ON;")
   cur.executemany(sql, list_best_director)
   conn.commit()
   return cur.lastrowid

def add_best_actor(conn, list_best_actor):

   sql = '''INSERT INTO best_actor(category_id, firstname, lastname, title, year) VALUES(?,?,?,?,?)'''
   cur = conn.cursor()
   cur.execute("PRAGMA foreign_keys = ON;")
   cur.executemany(sql, list_best_actor)
   conn.commit()
   return cur.lastrowid

if __name__ == "__main__":
   list_category = [
      ('Best Picture',), 
      ('Best Director',), 
      ('Best Actor',),
      ('Best Actress',)
    ]

   conn = create_connection("new_database.db")
   cat_id = add_category(conn, list_category)

   list_best_picture = [
      (1, "One Battle After Another", 2025),
      (1, "Anora", 2024),
      (1, "Oppenheimer", 2023),
      (1, "Everything Everywhere All at Once", 2022),
      (1, "CODA", 2021),
      (1, "Nomadland", 2020)
   ]

   best_picture_id = add_best_picture(conn, list_best_picture)

   list_best_director = [
      (2, "Paul Thomas", "Anderson", "male","One Battle After Another", 2025),
      (2, "Angora", "Sean", "male", "Baker", 2024),
      (2, "Christopher", "Nolan", "male", "Oppenheimer", 2023),
      (2, "Jane", "Campion", "female", "The Power of the Dog", 2021),
      (2, "Chloé", "Zhao", "female", "Nomadland", 2020)
   ]

   best_director_id = add_best_director(conn, list_best_director)

   list_best_actor = [
      (3, "Michael B.", "Jordan", "Sinners", 2025),
      (3, "Adrien", "Brody", "The Brutalist", 2024),
      (3, "Cillian", "Murphy", "Oppenheimer", 2023),
      (3, "Brendan", "Fraser", "The Whale", 2022),
      (3, "Will", "Smith", "King Richard", 2021),
      (3, "Anthony", "Hopkins", "The Father", 2020)
   ]

   best_actor_id = add_best_actor(conn, list_best_actor)

   print(cat_id, best_picture_id, best_director_id, best_actor_id)
   conn.commit()