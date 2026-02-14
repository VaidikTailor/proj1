from socket import *

Ip_adder_server = "192.168.28.148"   
port_server = 12000

Socket_client = socket(AF_INET, SOCK_DGRAM)

message = input("Type a message: ")
Socket_client.sendto(message.encode(), (Ip_adder_server, port_server))

reply, _ = Socket_client.recvfrom(2048)
print("Reply from server:", reply.decode())

Socket_client.close()
