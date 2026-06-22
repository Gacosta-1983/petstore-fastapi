import sqlite3

conn = sqlite3.connect("petstore.db", check_same_thread=False)
cursor = conn.cursor()

# =========================
# PETS
# =========================

cursor.execute("""
               CREATE TABLE IF NOT EXISTS pets (
                                                   id INTEGER PRIMARY KEY,
                                                   name TEXT NOT NULL,
                                                   status TEXT NOT NULL
               )
               """)

# =========================
# ORDERS
# =========================

cursor.execute("""
               CREATE TABLE IF NOT EXISTS orders (
                                                     id INTEGER PRIMARY KEY,
                                                     petId INTEGER NOT NULL,
                                                     quantity INTEGER NOT NULL,
                                                     status TEXT NOT NULL,
                                                     complete BOOLEAN NOT NULL
               )
               """)

# =========================
# USERS
# =========================

cursor.execute("""
               CREATE TABLE IF NOT EXISTS users (
                                                    id INTEGER PRIMARY KEY,
                                                    username TEXT UNIQUE NOT NULL,
                                                    firstName TEXT,
                                                    lastName TEXT,
                                                    email TEXT,
                                                    password TEXT NOT NULL,
                                                    phone TEXT,
                                                    userStatus INTEGER
               )
               """)

conn.commit()