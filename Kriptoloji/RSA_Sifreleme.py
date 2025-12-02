import random
import time
from math import gcd

#Asal sayi kontrolu
def is_prime(n): 
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):   #Asal sayi, karekokunden kucuk herhangi bir degere tam bolunemez.
        if n % i == 0:
            return False
    return True

#Sayi uretme
def generate_prime(min_value, max_value):
    while True:
        p = random.randint(min_value, max_value)
        if is_prime(p):
            return p

#Moduler tersini alma
def mod_inverse(e, euler):  #d sayisi hesaplama
    try:
        return pow(e, -1, euler)    #bunun aciklamasi sunumda verilmistir.
    except ValueError:
        return None

#Anahtar uretme
def generate_keys(min_value, max_value):
    # p = generate_prime(min_value, max_value)
    # q = generate_prime(min_value, max_value)
    p = 16801978750491299423902363530922143412991232502121540363677750012463018428838419679005135940868096460142137547313922521929533968202251688489896316864868516157029189699530338163271631041444946875257573994171983906998925062986411216086385409581153789852532983761113207189691476537220454345433977546362567572511483440995372054027549352207317023445259954003983717995183832107650609459157757143523117130901799522782475866759517651520786175460365205155822803645864147702089126280996468853267050600471397407873553447788524246536943921686922606440367839699229540737307141273049118860831504982750470954284335794967639166238581
    q = 19447354160557217570078466221878421811521197013794861737981254275310376126988639453461358778030036292396631169821915247288397418143953998089207014544638228554996509586634691880270040369546139313434588631256615426963127598129235126995451425513366500338863408329369346389095972440321284907285422436725699351166751235692277425036652681890158553540721968963209209942923062371401940761263997608634171551415204900448948068206400081372994363516076057802433757397868505309627402772406600672657202051650180330907303196122975116172345663792462451947319312448211387320794120606032667311521098085991788318857996078146199443600937

    while p == q:  # p ve q'nun farkli olmasini garanti et
        q = generate_prime(min_value, max_value)

    n = p * q
    euler = (p - 1) * (q - 1)

    e = 65537  # Genellikle kullanilan guvenli deger

    if gcd(e, euler) != 1:  # Eger uygun degilse rastgele bir e bul (gcd: ebob hesaplamasidir)
        e = random.randint(2, euler - 1)
        while gcd(e, euler) != 1:
            e = random.randint(2, euler - 1)

    print(f"p: {p}\nq: {q}\nn: {n}\neuler: {euler}\ne: {e}")
    print(f"Geçen süre: {time.time() - start_time} saniye\n")

    start_time2 = time.time()    

    d = mod_inverse(e, euler)
    if d is None:
        return generate_keys(min_value, max_value)  # Gecersiz d bulduysa tekrar uret
    
    print(f"d: {d}")
    print(f"d için Geçen süre: {time.time() - start_time2} saniye\n")


    public_key = (e, n)
    private_key = (d, n)
    
    return public_key, private_key

def encrypt(message, public_key):
    e, n = public_key
    encrypted_message = [pow(ord(char), e, n) for char in message]
    return encrypted_message

def decrypt(encrypted_message, private_key):
    d, n = private_key
    decrypted_message = ''.join([chr(pow(char, d, n)) for char in encrypted_message])
    return decrypted_message

start_time = time.time()
# Daha buyuk asal sayilar secelim (48 bitlik max sayi ile min sayi seçilmiştir.)
public_key, private_key = generate_keys(140737488355328, 281474976710655)

# print("Public Key:", public_key)
# print("Private Key:", private_key)

message = "Durali ASAN"
print("Mesaj:", message)


start_time3 = time.time()
encrypted_message = encrypt(message, public_key)
print("Sifreli Mesaj:", encrypted_message)
print(f"enc için Geçen süre: {time.time() - start_time3} saniye\n\n\n")

start_time4 = time.time()
decrypted_message = decrypt(encrypted_message, private_key)
print("Cozulmus Mesaj:", decrypted_message)
print(f"des için Geçen süre: {time.time() - start_time4} saniye\n\n\n")

