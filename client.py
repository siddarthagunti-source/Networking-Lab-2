
import socket

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to DNS server
client.connect(('127.0.0.1', 5000))

# Accept domain name from user
domain = input("Enter domain name: ")

# Send domain name to server
client.send(domain.encode())

# Receive IP address from server
response = client.recv(1024).decode()

# Display result
print("Server Response:", response)

# Close connection
client.close()
