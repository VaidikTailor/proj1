from socket import *

server_ip = "0.0.0.0"  
server_port = 12000

server_socket = socket(AF_INET, SOCK_DGRAM)
server_socket.bind((server_ip, server_port))

print("UDP Server ready on 192.168.28.148:12000")

while True:
    message, client_address = server_socket.recvfrom(2048)
    print("Received from", client_address, ":", message.decode())

    reply = "Echo: " + message.decode()
    server_socket.sendto(reply.encode(), client_address)
