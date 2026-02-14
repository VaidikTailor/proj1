from socket import *

Ip_adder_server = "192.168.28.148"
port_server = 13000

Socket_client = socket(AF_INET, SOCK_STREAM)
Socket_client.connect((Ip_adder_server, port_server))

message = input("Type a message: ")
Socket_client.send(message.encode())

reply = Socket_client.recv(2048).decode()
print("Reply from server:", reply)

Socket_client.close()
