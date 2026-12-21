import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = '127.0.0.1'
port = 12345

#Operacao que estabelece conexao com os respectivos host e port
client_socket.connect((host, port))

message = "Hello!"

#Aqui a string vai ser transformada em bytes e logo em seguida enviada ao servidor
client_socket.send(message.encode())

#Encerra conexao
client_socket.close()