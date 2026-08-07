import sqlite3

connection = sqlite3.connect("database/attacks.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS attacks (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    timestamp TEXT,

    ip_address TEXT,

    username TEXT,

    password TEXT

)
""")

connection.commit()

print("Table created successfully!")

connection.close()
