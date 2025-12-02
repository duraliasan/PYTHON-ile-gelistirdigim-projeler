# -*- coding: utf-8 -*-
from socket import *

serverName = '127.0.0.1'
serverPort = 12345

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

username = input('Username: ')
clientSocket.send(username.encode())

response = clientSocket.recv(1024).decode()
if response.startswith("Kullanici adi zaten var"):
    print(response)
    clientSocket.close()
else:
    print(f'Hosgeldiniz {username} TCP ile baglisiniz')

    while True:
        message = input('Mesaj: ')
        clientSocket.send(message.encode())
        if message.strip().lower() == "gorusuruz":
            clientSocket.close()
            break