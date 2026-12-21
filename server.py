import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = '127.0.0.1'
port = 12345


server_socket.bind((host, port))


server_socket.listen(5)

print("Server is listening on port", port)


client_socket, addr = server_socket.accept()

print("Connected to client:", addr)


data = client_socket.recv(1024).decode()

print("Received:", data)


client_socket.close()
server_socket.close()

