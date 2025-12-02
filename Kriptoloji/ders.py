harf_sozlugu = {
    "A": "B",
    "B": "D",
    "C": "F",
    "D": "H",
    "E": "J",
    "F": "L",
    "G": "N",
    "H": "P",
    "I": "R",
    "J": "T",
    "K": "V",
    "L": "X",
    "M": "Z",
    "N": "A",
    "O": "C",
    "P": "E",
    "Q": "G",
    "R": "I",
    "S": "K",
    "T": "M",
    "U": "O",
    "V": "Q",
    "W": "S",
    "X": "U",
    "Y": "W",
    "Z": "Y"
}


def harfi_bul(karsilik, sozluk):
    for harf, k in sozluk.items():
        if k == karsilik:
            return harf


def Sifreleme(metin, anahtar):
    ilkKarmasa = ""
    sifre = ""
    for karakter in metin:
        karakter = harf_sozlugu.get(karakter)
        ilkKarmasa += karakter
    for i in range(len(ilkKarmasa)):
        sifreKarakter = ord(ilkKarmasa[i]) % 26 + ord(anahtar[i % len(anahtar)]) % 26
        sifre += chr(sifreKarakter % 26 + ord("A"))
    return sifre


def Cozme(sifre, anahtar):
    ilkcozum = ""
    cozum = ""
    for i in range(len(sifre)):
        sifreKarakter = ord(sifre[i]) % 26 - ord(anahtar[i % len(anahtar)]) % 26
        ilkcozum += chr(sifreKarakter % 26 + ord("A"))
    for karakter in ilkcozum:
        harf = harfi_bul(karakter, harf_sozlugu)
        cozum += harf
    return cozum


metin = input("metin girin bosluksuz buyuk harf: ")
anahtar = input("anahtar girin bosluksuz buyuk harf: ")

sifre = Sifreleme(metin, anahtar)
cozum = Cozme(sifre, anahtar)
print("Sifre: " + sifre)
print("Cozum: " + cozum)

print("Cikmak icin herhangi bir tusa basin...")
input()
