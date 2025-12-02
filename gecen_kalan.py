with open("ogrenciler.txt", "r") as dosya:
    ogrenciler = dosya.readlines()
for i in ogrenciler:
    ad, soyad, vizeNot, finalNot = i.split(" ")
    ortalama = str(int(vizeNot) * 0.4 + int(finalNot) * 0.6)
    if float(ortalama) < 60:
        dosya = open("kalanlar.txt", "a")
        print(ad + " " + soyad + " VizeNOT: " + vizeNot + " FinalNOT: " + finalNot + " OrtalamaNOT: " + ortalama)
        dosya.close()
    else:
        dosya = open("gecenler.txt", "a")
        print(ad + " " + soyad + " VizeNOT: " + vizeNot + " FinalNOT: " + finalNot + " OrtalamaNOT: " + ortalama)
        dosya.close()