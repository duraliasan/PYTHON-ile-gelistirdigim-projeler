import random

alanSayisi = int(input("Alan girin: "))
alan = [["0" for _ in range(alanSayisi)] for _ in range(alanSayisi)]
sayac = alanSayisi
oranSayaci = 0
hamle = 0

for i in alan:
    print("X" if "X" in i else "0")

while True:
    satir, sutun = random.randint(0, alanSayisi - 1), random.randint(0, alanSayisi - 1)

    if alan[satir][sutun] == "0":
        if "X" not in alan[satir]:
            sayac -= 1
            oranSayaci += 1
        hamle += 1
        alan[satir][sutun] = "X"
        print("Üretilen koordinat --> ({},{}) Kalan Işıklı Birim: {}".format(satir, sutun, sayac))

    else:
        print("Üretilen koordinat --> ({},{}) Daha önce üretildi".format(satir, sutun))

    if sayac == 0:
        print("Işık tamamen kesildi. Hamle sayısı: {}, Perde oluşma yüzdesi: {}".format(hamle, oranSayaci/hamle))
        break
