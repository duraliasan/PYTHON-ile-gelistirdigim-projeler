# -*- coding: utf-8 -*-
from socket import *
import threading

# İstemciler ve usernames saklamak için sözlük
istemciler = {}
usernames = set()

def TCP(connectionSocket, addr):
    try:
        username = connectionSocket.recv(1024).decode()
        if username in usernames:
            connectionSocket.send("Bu kullanici adi zaten var. Lutfen baska kullanici adi girin".encode())
            connectionSocket.close()
            return
        else:
            usernames.add(username)
            istemciler[username] = ('TCP', connectionSocket)
            print(f"{username}[TCP] ile baglanmistir, hosgeldiniz")

        while True:
            mesaj = connectionSocket.recv(1024).decode()
            if not mesaj:
                break
            print(f"{username}[TCP]: {mesaj}")
            yayinla(f"{username}[TCP]: {mesaj}", connectionSocket)
    finally:
        print(f"{username} sohbet odasindan ayrildi")
        usernames.remove(username)
        del istemciler[username]
        connectionSocket.close()

def UDP(serverSocket):
    while True:
        mesaj, istemci_adresi = serverSocket.recvfrom(1024)
        username, mesaj = mesaj.decode().split(':', 1)
        if username not in usernames:
            if username in [kullanici for kullanici, (proto, addr) in istemciler.items() if proto == 'UDP']:
                serverSocket.sendto("Bu kullanici adi zaten var. Lutfen baska kullanici adi girin".encode(), istemci_adresi)
            else:
                usernames.add(username)
                istemciler[username] = ('UDP', istemci_adresi)
                print(f"{username}[UDP] ile baglanmistir, hosgeldiniz")
        elif mesaj.strip().lower() == "gorusuruz":
            print(f"{username} sohbet odasindan ayrildi")
            usernames.remove(username)
            del istemciler[username]
        else:
            print(f"{username}[UDP]: {mesaj}")
            yayinla(f"{username}[UDP]: {mesaj}", serverSocket)

def yayinla(mesaj, kaynak_soket=None):
    for username, (proto, istemci) in istemciler.items():
        if proto == 'TCP' and kaynak_soket != istemci:
            istemci.send(mesaj.encode())
        elif proto == 'UDP':
            istemci.sendto(mesaj.encode(), istemci)

TCPPort = 12345
UDPPort = 12346

# TCP sunucusu
tcp_sunucu_soketi = socket(AF_INET, SOCK_STREAM)
tcp_sunucu_soketi.bind(('', TCPPort))
tcp_sunucu_soketi.listen(5)
print('TCP sunucu mesaj almaya hazir')

# UDP sunucusu
udp_sunucu_soketi = socket(AF_INET, SOCK_DGRAM)
udp_sunucu_soketi.bind(('', UDPPort))
print('UDP sunucu mesaj almaya hazir')

tcp_thread = threading.Thread(target=lambda: [TCP(*tcp_sunucu_soketi.accept()) for _ in iter(int, 1)])
tcp_thread.start()

udp_thread = threading.Thread(target=lambda: UDP(udp_sunucu_soketi))
udp_thread.start()
