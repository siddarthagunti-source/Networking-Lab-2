
import socket

# Create DNS server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server to IP address and port
server.bind(('127.0.0.1', 5000))

# Listen for client connections
server.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    conn, addr = server.accept()
    print("Connected to client:", addr)

    # Receive domain name from client
    domain = conn.recv(1024).decode()

    print("Received domain:", domain)

    try:
        # Resolve domain name into IP address
        ip_address = socket.gethostbyname(domain)
        response = "IP Address: " + ip_address

    except socket.gaierror:
        response = "Domain name not found!"

    # Send result to client
    conn.send(response.encode())

    print("Response sent:", response)

    conn.close()
