# Durali Asan
# 20010011063

from datetime import datetime



def ekranTemizle():
    print("\n" * 50)



def listeleme():
    with open('personeller.txt', 'r') as okuma:
        for personel in okuma.readlines():
            veri = personel.split(" ")
            print("ID: {}\nUyruk: {}   Kimlik NO: {} \nAd Soyad: {} {} \nDogum Tarihi: {}  Cinsiyet: {} \nMedeni Hal: {}  Cocuk Sayisi: {} \nTecrube: {} Sene  Maas: {}TL\n\n".format(veri[0], veri[1], veri[2], veri[3], veri[4], veri[5], veri[6], veri[7], veri[8], veri[9], veri[10].replace("\n", "")))



def ekleme():
    ekranTemizle()
    while True:
        uyruk = input('(1- T.C.)\n(2- Yabanci)\nUyruk giriniz: ')
        if uyruk == '1':
            uyruk = 'T.C.'
            break
        elif uyruk == '2':
            uyruk = 'Yabanci'
            break
        else:
            ekranTemizle()
            print('Hatali Giris\n\n')

    ekranTemizle()
    while True:
        kimlikNo = input('11 haneli kimlik numarasi giriniz: ')
        if len(kimlikNo) != 11:
            ekranTemizle()
            print('Kimlik numarasi 11 haneli olmali!\n\n')
            continue
        try:
            int(kimlikNo)
            break
        except:
            ekranTemizle()
            print('Kimlik Numarasi sadece sayilardan olusmalidir!\n\n')

    ekranTemizle()
    while True:
        ad = input('Isim: ')
        soyad = input('Soyisim: ')

        if ad.isalpha() and soyad.isalpha():
            break
        else:
            ekranTemizle()
            print('Ad ve soyad harflerden baska karakter icermemeli!\n\n')

    ekranTemizle()
    while True:
        try:
            gun, ay, yil = input('Ornek: 31-12-1990\n\n Dogum tarihi: ').split("-")
            dogumTarihi, _ = str(datetime(int(yil), int(ay), int(gun))).split(' ')
            break
        except:
            ekranTemizle()
            print("Bilgilerde yanlislik var!\n\n")

    ekranTemizle()
    while True:
        cinsiyet = input('(1- Erkek)\n(2- Kadin)\nCinsiyet giriniz: ')
        if cinsiyet == '1':
            cinsiyet = 'Erkek'
            break
        elif cinsiyet == '2':
            cinsiyet = 'Kadin'
            break
        else:
            ekranTemizle()
            print('Hatali Giris\n\n')

    ekranTemizle()
    while True:
        medeniHal = input('(1- Evli)\n(2- Bekar)\nMedeni Hal giriniz: ')
        if medeniHal == '1':
            medeniHal = 'Evli'
            break
        elif medeniHal == '2':
            medeniHal = 'Bekar'
            break
        else:
            ekranTemizle()
            print('Hatali Giris\n\n')


    ekranTemizle()
    while True:
        cocukSayisi = input('Cocuk Sayisi: ')
        try:
            int(cocukSayisi)
            break
        except:
            ekranTemizle()
            print('Sadece sayi girebilirsiniz!\n\n')

    ekranTemizle()
    while True:
        tecrubeSene = input('Tecrube Senesi: ')
        try:
            int(tecrubeSene)
            break
        except:
            ekranTemizle()
            print('Sadece sayi girebilirsiniz!\n\n')

    ekranTemizle()
    while True:
        maas = input('Maas (TL cinsinden): ')
        try:
            int(maas)
            break
        except:
            ekranTemizle()
            print('Sadece sayi girebilirsiniz!\n\n')

    ekranTemizle()
    while True:
        print("\n\n\n\nUyruk: {}   Kimlik NO: {} \nAd Soyad: {} {} \nDogum Tarihi: {}  Cinsiyet: {} \nMedeni Hal: {}  Cocuk Sayisi: {} \nTecrube: {} Sene  Maas: {}TL\n".format(uyruk, kimlikNo, ad, soyad, dogumTarihi, cinsiyet, medeniHal, cocukSayisi, tecrubeSene, maas))
        onay = input("(0-Hayir)\n(1-Evet)\nBu calisani kaydetmek istiyor musun?")
        if onay == "0":
            break
        elif onay == "1":
            with open("personeller.txt", "r+") as dosya:
                id = int(dosya.readlines()[-1].split(" ")[0]) + 1
                dosya.write("\n{} {} {} {} {} {} {} {} {} {} {}".format(str(id), uyruk, kimlikNo, ad, soyad, dogumTarihi, cinsiyet, medeniHal, cocukSayisi, tecrubeSene, maas))
            break
        else:
            continue




def guncelleme():
    def degistirme(personel):
        print("ID: {}".format(personel[0]))
        print("1- Uyruk: {}".format(personel[1]))
        print("2- KimlikNo: {}".format(personel[2]))
        print("3- Ad: {}".format(personel[3]))
        print("4- Soyad: {}".format(personel[4]))
        print("5- Dogum tarihi: {}".format(personel[5]))
        print("6- Cinsiyet: {}".format(personel[6]))
        print("7- Medeni hal: {}".format(personel[7]))
        print("8- Cocuk Sayisi: {}".format(personel[8]))
        print("9- Tecrube Senesi: {}".format(personel[9]))
        print("10-Maas: {}".format(personel[10]))
        print("0- Cikis")
        secim = input("Hangi kismi degistireceksiniz?")
        try:
            if secim == "0":
                pass
            elif secim == "1":
                while True:
                    uyruk = input('(1- T.C.)\n(2- Yabanci)\nUyruk giriniz: ')
                    if uyruk == '1':
                        personel[1] = 'T.C.'
                        break
                    elif uyruk == '2':
                        personel[1] = 'Yabanci'
                        break
                    else:
                        ekranTemizle()
                        print('Hatali Giris\n\n')
            elif secim == "2":
                while True:
                    kimlikNo = input('11 haneli kimlik numarasi giriniz: ')
                    if len(kimlikNo) != 11:
                        ekranTemizle()
                        print('Kimlik numarasi 11 haneli olmali!\n\n')
                        continue
                    try:
                        int(kimlikNo)
                        personel[2] = kimlikNo
                        break
                    except:
                        ekranTemizle()
                        print('Kimlik Numarasi sadece sayilardan olusmalidir!\n\n')
            elif secim == "3":
                while True:
                    ad = input('Isim: ')
                    if ad.isalpha():
                        personel[3] = ad
                        break
                    else:
                        ekranTemizle()
                        print('Ad harflerden baska karakter icermemeli!\n\n')
            elif secim == "4":
                while True:
                    soyad = input('Soyisim: ')
                    if soyad.isalpha():
                        personel[4] = soyad
                        break
                    else:
                        ekranTemizle()
                        print('Soyad harflerden baska karakter icermemeli!\n\n')
            elif secim == "5":
                while True:
                    try:
                        gun, ay, yil = input('Ornek: 31-12-1990\n\n Dogum tarihi: ').split("-")
                        dogumTarihi, _ = str(datetime(int(yil), int(ay), int(gun))).split(' ')
                        personel[5] = dogumTarihi
                        break
                    except:
                        ekranTemizle()
                        print("Bilgilerde yanlislik var!\n\n")
            elif secim == "6":
                while True:
                    cinsiyet = input('(1- Erkek)\n(2- Kadin)\nCinsiyet giriniz: ')
                    if cinsiyet == '1':
                        personel[6] = 'Erkek'
                        break
                    elif cinsiyet == '2':
                        personel[6] = 'Kadin'
                        break
                    else:
                        ekranTemizle()
                        print('Hatali Giris\n\n')
            elif secim == "7":
                while True:
                    medeniHal = input('(1- Evli)\n(2- Bekar)\nMedeni Hal giriniz: ')
                    if medeniHal == '1':
                        personel[7] = 'Evli'
                        break
                    elif medeniHal == '2':
                        personel[7] = 'Bekar'
                        break
                    else:
                        ekranTemizle()
                        print('Hatali Giris\n\n')
            elif secim == "8":
                while True:
                    cocukSayisi = input('Cocuk Sayisi: ')
                    try:
                        int(cocukSayisi)
                        personel[8] =cocukSayisi
                        break
                    except:
                        ekranTemizle()
                        print('Sadece sayi girebilirsiniz!\n\n')
            elif secim == "9":
                while True:
                    tecrubeSene = input('Tecrube Senesi: ')
                    try:
                        int(tecrubeSene)
                        personel[9] = tecrubeSene
                        break
                    except:
                        ekranTemizle()
                        print('Sadece sayi girebilirsiniz!\n\n')
            elif secim == "10":
                while True:
                    maas = input('Maas (TL cinsinden): ')
                    try:
                        int(maas)
                        personel[10] = maas
                        break
                    except:
                        ekranTemizle()
                        print('Sadece sayi girebilirsiniz!\n\n')
            return personel

        except:
            print("Yanlis Degerler!! Personel kaydedilmedi")
            return None

    listeleme()
    print("\n")
    ID = input("Degistirmek istedigin kisinin ID'sini gir: ")
    dosya = open("personeller.txt", "r")
    for i in dosya.readlines():
        if ID == i.split(" ")[0]:
            personel = i.split(" ")
            break
    dosya.close()
    try:
        print("ID: {}\nUyruk: {}   Kimlik NO: {} \nAd Soyad: {} {} \nDogum Tarihi: {}  Cinsiyet: {} \nMedeni Hal: {}  Cocuk Sayisi: {} \nTecrube: {} Sene  Maas: {}TL\n\n".format(personel[0], personel[1], personel[2], personel[3], personel[4], personel[5], personel[6], personel[7], personel[8], personel[9], personel[10]))
    except:
        ekranTemizle()
        print("ID bulunamadi!")
    try:
        degisim = degistirme(personel=personel)
        if degisim == None:
            pass
        else:
            print("ID: {}\nUyruk: {}   Kimlik NO: {} \nAd Soyad: {} {} \nDogum Tarihi: {}  Cinsiyet: {} \nMedeni Hal: {}  Cocuk Sayisi: {} \nTecrube: {} Sene  Maas: {}TL\n\n".format(degisim[0], degisim[1], degisim[2], degisim[3], degisim[4], degisim[5], degisim[6], degisim[7], degisim[8], degisim[9], degisim[10]))
            secim = input("(0-Hayir)\n(1-Evet)\nGuncellemeyi onayliyor musun?")
            if secim == "1":
                guncelPersonel = "{} {} {} {} {} {} {} {} {} {} {}".format(degisim[0], degisim[1], degisim[2], degisim[3], degisim[4], degisim[5], degisim[6], degisim[7], degisim[8], degisim[9], degisim[10])
                with open("personeller.txt", "r") as dosya:
                    veri = dosya.read().split("\n")
                for i in range(len(veri)):
                    if veri[i].split(" ")[0] == degisim[0]:
                        veri[i] = guncelPersonel.replace("\n", "")
                        break
                guncelVeri = "".replace("\n", "")
                for i in veri:
                    guncelVeri = guncelVeri + i + "\n"
                with open("personeller.txt", "w") as dosya:
                    dosya.write(guncelVeri[:-1])
            else:
                print("KAYDEDILMEDI!!")
    except:
        ekranTemizle()
        print("Yanlis degerler!!")




def silme():
    def sil(id):
        with open("personeller.txt", "r") as dosya:
            personeller = dosya.readlines()
        for i in range(len(personeller)):
            if personeller[i].split(" ")[0] == id:
                del personeller[i]
                break
        guncelVeri = "".replace("\n", "")
        for i in personeller:
            if i != " ":
                guncelVeri = guncelVeri + i.replace("\n", "") + "\n"
        with open("personeller.txt", "w") as dosya:
            dosya.write(guncelVeri[:-1])


    listeleme()
    id = input("Silmek istedigin personelin ID'sini girin: ")
    try:
        sil(id=id)
    except:
        print("Hata Meydana Geldi!")





def gider():
    toplam = 0
    with open("personeller.txt", "r") as dosya:
        personeller = dosya.readlines()
    for i in personeller:
        personel = i.split(" ")
        print("Ad Soyad: {} {}\nMaas: {}".format(personel[3], personel[4], personel[10]))
        toplam = toplam + int(personel[10])
    print("\nOdenen Toplam Ucret: " + str(toplam))





def zam():
    def onerilenzam(personel):
        zamm = 0
        if personel[7] == "Evli":
            zamm = zamm + 5000
        zamm = zamm + int(personel[8]) * 500
        zamm = zamm + int(personel[9]) * 1500
        return str(zamm)

    with open("personeller.txt", "r") as dosya:
        personeller = dosya.readlines()
    for i in personeller:
        personel = i.split(" ")
        print("ID: {} Ad Soyad: {} {}\nMaas: {}\nOnerilen Zam Miktari: {}\n\n".format(personel[0], personel[3], personel[4], personel[10].replace("\n", ""), onerilenzam(personel)))
    id = input("Zam Yapmak istediginiz personel ID'sini girin: ")
    ekranTemizle()
    for i in range(len(personeller)):
        personel = personeller[i].split(" ")
        if personel[0] == id:
            print("ID: {} Ad Soyad: {} {}\nMaas: {}\nOnerilen Zam Miktari: {}\n\n".format(personel[0], personel[3], personel[4], personel[10].replace("\n", ""), onerilenzam(personel)))
            try:
                yeniZam = input("Yapmak istediginiz zam miktari: ")
                ekranTemizle()
                personel[10] = str(int(personel[10]) + int(yeniZam))
                guncelPersonel = "{} {} {} {} {} {} {} {} {} {} {}".format(personel[0], personel[1], personel[2], personel[3], personel[4], personel[5], personel[6], personel[7], personel[8], personel[9], personel[10])
                with open("personeller.txt", "r") as dosya:
                    veri = dosya.read().split("\n")
                for i in range(len(veri)):
                    if veri[i].split(" ")[0] == personel[0]:
                        veri[i] = guncelPersonel.replace("\n", "")
                        break
                guncelVeri = "".replace("\n", "")
                for i in veri:
                    guncelVeri = guncelVeri + i + "\n"
                with open("personeller.txt", "w") as dosya:
                    dosya.write(guncelVeri[:-1])
                print("KAYDEDILDI!")
            except:
                print("Zam YAPILAMADI!!")
                return


while True:
    print("\n\n0-Cikis")
    print("1-Personel Listeleme")
    print("2-Personel Ekleme")
    print("3-Personel Guncelle")
    print("4-Personel Silme")
    print("5-Personellerin Giderlerini hesaplama")
    print("6-Personel Maaslarina Zam")
    secim = input("Seciminizi Yapin: ")

    if secim == "0":
        break
    elif secim == "1":
        ekranTemizle()
        listeleme()
    elif secim == "2":
        ekranTemizle()
        ekleme()
    elif secim == "3":
        ekranTemizle()
        guncelleme()
    elif secim == "4":
        ekranTemizle()
        silme()
    elif secim == "5":
        ekranTemizle()
        gider()
    elif secim == "6":
        ekranTemizle()
        zam()
    else:
        ekranTemizle()
        print("YANLIS SECIM YAPTINIZ!\n\n")
