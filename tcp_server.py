from socket import *

server_ip = "0.0.0.0"   # Listen on all interfaces inside the VM
server_port = 13000

server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind((server_ip, server_port))
server_socket.listen(1)

print("TCP Server ready on 192.168.28.148:13000")

connection_socket, addr = server_socket.accept()
print("Connected by", addr)

message = connection_socket.recv(2048).decode()
print("Received:", message)

reply = "Echo: " + message
connection_socket.send(reply.encode())

connection_socket.close()
server_socket.close()
