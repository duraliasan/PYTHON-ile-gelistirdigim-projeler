# -*- coding: utf-8 -*-
from socket import *

serverName = '127.0.0.1'
serverPort = 12346

clientSocket = socket(AF_INET, SOCK_DGRAM)

username = input('Username: ')
clientSocket.sendto(f'{username}:'.encode(), (serverName, serverPort))

response, serverAddress = clientSocket.recvfrom(1024)
if response.decode().startswith("Bu kullanici zaten var"):
    print(response.decode())
    clientSocket.close()
else:
    print(f'Hosgeldiniz {username} UDP ile bağlisiniz')

    while True:
        message = input('Mesaj: ')
        clientSocket.sendto(f'{username}:{message}'.encode(), (serverName, serverPort))
        if message.strip().lower() == "gorusuruz":
            clientSocket.close()
            break
