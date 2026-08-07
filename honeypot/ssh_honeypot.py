import socket
import sqlite3
from datetime import datetime

print("Program started")

# Create TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to port 2222
server.bind(("0.0.0.0", 2222))

# Start listening
server.listen(5)

print("SSH Honeypot listening on port 2222...")

# Connect to database
connection = sqlite3.connect("database/attacks.db")
cursor = connection.cursor()

while True:

    print("Waiting for connection...")

    client_socket, address = server.accept()

    print("Connection received from:", address)

    # Send fake SSH banner
    client_socket.send(b"SSH-2.0-OpenSSH_8.2\r\n")

    # Ask username
    client_socket.send(b"Username: ")
    username = client_socket.recv(1024).decode().strip()

    print("Username:", username)

    # Ask password
    client_socket.send(b"Password: ")
    password = client_socket.recv(1024).decode().strip()

    print("Password:", password)

    # ⭐ STEP 5 GOES HERE ⭐
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save into database
    cursor.execute("""
    INSERT INTO attacks (
        timestamp,
        ip_address,
        username,
        password
    )
    VALUES (?, ?, ?, ?)
    """, (
        timestamp,
        address[0],
        username,
        password
    ))

    connection.commit()

    print("Attack saved successfully!")

    client_socket.close()
