import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = '127.0.0.1'
port = 12345

#Conecta o servidor ao host e a porta respectivamente
server_socket.bind((host, port))

#Aqui indica que o servidor esta aguardando por clientes (fila de 5)
server_socket.listen(5)

print("Server is listening on port", port)

#E uma operacao bloqueante, ou seja signifca que o programa vai travar aqui ate algum cliente ser conectado e aceito pelo servidor
#client_socket vai ser o socket de conexao do cliente e addr vai ter os dados especificos do cliente
client_socket, addr = server_socket.accept()

print("Connected to client:", addr)

#Signifca que  oservidor esta preparado para receber informacoes do cliente de no maximo 1024 bytes
#Logo em seguida os bytes sao decodificados para serem transformados em uma string
data = client_socket.recv(1024).decode()

print("Received:", data)

#Encerra conexao
client_socket.close()
server_socket.close()

