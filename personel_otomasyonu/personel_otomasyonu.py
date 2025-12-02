import random
from os import system, name

urunler = {}


def ekranTemizleme():
    temizle = lambda: system("cls" if name == "posix" else "cls")
    temizle()


def barkod():
    return str(random.randint(1000, 9999))


def menu():
    print("0 - Cıkıs\n1 - Urun Ekleme\n2 - Urunleri listeleme\n3- Urun Silme\n4 - Urun Guncelleme\n")
    secim = input("Yapmak istediginiz islemi secin:")
    if secim == "0":
        return
    elif secim == "1":
        ekle()
    elif secim == "2":
        listele()
    elif secim == "3":
        sil()
    elif secim == "4":
        guncelle()
    else:
        ekranTemizleme()
        print("Dogru degerler giriniz!\n\n")
    menu()


def dosyadanSozlugeYazma():
    with open("personel_otomasyonu.txt", "r") as dosya:
        liste = []
        for i in dosya.readlines():
            liste.append(i.split(" "))
        for urun in liste:
            urunler.setdefault(urun[0], urun[1:5])
    return urunler


def sozluktenDosyayaYazma(urunler):
    with open("personel_otomasyonu.txt", "w") as dosya:
        for i in urunler.keys():
            dosya.write(i + " ")
            for x in urunler[i]:
                dosya.write(x + " ")
            dosya.write("\n")


def listele():
    ekranTemizleme()
    with open("personel_otomasyonu.txt", "r") as dosya:
        print(dosya.read())


def ekle():
    ekranTemizleme()
    for i in range(int(input("Kac cesit urun eklemek istiyorsun ? :"))):
        ekranTemizleme()
        urun = []
        urun.clear()
        urun.append(input(str(i + 1) + ". Urun adi         : "))
        urun.append(input(str(i + 1) + ". Urun sayisi      : ") + "adet")
        urun.append(input(str(i + 1) + ". Son kullanim yili: ") + "STT")
        urun.append(input(str(i + 1) + ". Urun fiyati      : ") + "TL")
        barkodNu = barkod()
        for i in urunler.keys():
            if i == barkodNu:
                barkodNu = barkod()
        urunler.setdefault(barkodNu, urun)
    sozluktenDosyayaYazma(urunler)
    ekranTemizleme()


def guncelle():
    ekranTemizleme()
    listele()
    print("\n\n")
    barkodNu = input("Hangi barkodlu urunu degistirmek istersin? (Cıkmak icin 0'a basin): ")
    if barkodNu == "0":
        return
    for i in urunler.keys():
        if i == barkodNu:
            urunler[i][0] = input("Urun adi         : ")
            urunler[i][1] = input("Urun sayisi      : ") + "adet"
            urunler[i][2] = input("Son kullanim yili: ") + "STT"
            urunler[i][3] = input("Urun fiyati      : ") + "TL"
            break
    sozluktenDosyayaYazma(urunler)
    ekranTemizleme()


def sil():
    ekranTemizleme()
    listele()
    silinecekUrun = input("Silmek istediginiz urun barkodunu giriniz (Cıkmak icin 0'a basin) : ")
    urunler = dosyadanSozlugeYazma()
    for i in urunler.keys():
        if silinecekUrun == i:
            urunler = dosyadanSozlugeYazma()
            urunler.pop(silinecekUrun)
            sozluktenDosyayaYazma(urunler)
            break
    ekranTemizleme()


print("------------------------------\nOTOMASYONA HOSGELDINIZ\n------------------------------")
dosyadanSozlugeYazma()
menu()
