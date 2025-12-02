from sympy import isprime
from random import getrandbits

def generate_large_prime(bits):
    while True:
        # Rastgele bir sayi üret
        num = getrandbits(bits)
        # Sayıyı asal olup olmadığını kontrol et
        if isprime(num):
            return num

# 1024 bitlik iki asal sayı üret
prime1 = generate_large_prime(2048)
prime2 = generate_large_prime(2048)

print(f"Prime 1: {prime1}")
print(f"Prime 2: {prime2}")
