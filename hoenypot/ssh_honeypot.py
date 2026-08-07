import socket

print("Program started")

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to port 2222
server.bind(("0.0.0.0", 2222))

# Listen for connections
server.listen(5)

print("SSH Honeypot listening on port 2222...")

while True:
    client_socket, address = server.accept()

    print("Connection received from:", address)

    client_socket.close()