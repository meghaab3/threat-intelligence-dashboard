import sqlite3

# Connect to the database
connection = sqlite3.connect("database/attacks.db")

# Create a cursor
cursor = connection.cursor()

# Count total attacks
cursor.execute("SELECT COUNT(*) FROM attacks")

total_attacks = cursor.fetchone()[0]

print("========== Threat Intelligence ==========")
print("Total Attacks:", total_attacks)
cursor.execute("""
SELECT ip_address, COUNT(*)
FROM attacks
GROUP BY ip_address
ORDER BY COUNT(*) DESC
LIMIT 1
""")

top_ip = cursor.fetchone()

print("Top Attacker IP:", top_ip[0])

print("Number of Attacks:", top_ip[1])
# Find the most common username
cursor.execute("""
SELECT username, COUNT(*)
FROM attacks
GROUP BY username
ORDER BY COUNT(*) DESC
LIMIT 1
""")

top_username = cursor.fetchone()

print("Most Common Username:", top_username[0])

print("Username Attempts:", top_username[1])
# Find the most common password
cursor.execute("""
SELECT password, COUNT(*)
FROM attacks
GROUP BY password
ORDER BY COUNT(*) DESC
LIMIT 1
""")

top_password = cursor.fetchone()

print("Most Common Password:", top_password[0])
print("Password Attempts:", top_password[1])
print("\n========== Latest 5 Attacks ==========")

cursor.execute("""
SELECT id, timestamp, ip_address, username, password
FROM attacks
ORDER BY id DESC
LIMIT 5
""")

latest_attacks = cursor.fetchall()

for attack in latest_attacks:
    print("--------------------------------------------")
    print("ID        :", attack[0])
    print("Time      :", attack[1])
    print("IP Address:", attack[2])
    print("Username  :", attack[3])
    print("Password  :", attack[4])

print("--------------------------------------------")

connection.close()
