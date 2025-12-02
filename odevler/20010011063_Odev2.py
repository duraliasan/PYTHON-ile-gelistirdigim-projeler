import random
from math import *

Kelime_listesi = ["system", "data", "algorithm", "such", "base", "node", "model", "case", "program", "information",
                  "set", "code", "function", "process", "application", "software", "class", "point", "type", "network",
                  "tree", "object", "element", "input", "operation", "level", "memory", "table", "order", "file",
                  "variable", "language", "write", "list", "structure", "compute", "sequence", "computer", "bit",
                  "probability", "machine", "array", "page", "error", "step", "search", "most", "path", "graph", "web",
                  "length", "several", "security", "proof", "access", "obtain", "matrix", "task", "image", "form",
                  "return", "interface", "resource", "address", "implementation", "loop", "first", "read", "location",
                  "hardware", "behavior", "programming", "field", "key", "parameter", "distribution", "definition",
                  "instance", "interaction", "internet", "representation", "edge", "stack", "return", "procedure",
                  "link", "output", "block", "domain", "store", "call", "device", "server", "static", "dataset",
                  "detection", "write", "execute", "least", "key"]
SesliHarf_listesi = ["a", "e", "i", "o", "u"]
SessizHarf_listesi = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]
kullanilmis_harf = []

while True:
    print("0-Cikis\n1-Oyun\n")
    islem = input("Lutfen yapmak istediginiz islemi giriniz: ")
    kullanilmis_harf.clear()

    if islem == "0":
        break

    elif islem == "1":
        kelime = Kelime_listesi[random.randint(0, len(Kelime_listesi) - 1)]
        yanlisHakki = ceil(len(kelime)/2)
        tahmin = ["_"] * len(kelime)
        puan = 0
        print("\n\n\n\n\n(kolaylık olsun diye) Kelime: " + kelime + "\n\n\n")

        while True:
            print(tahmin)

            while True:
                harf = input("\nBir harf girin: ").lower()
                if harf not in SesliHarf_listesi and harf not in SessizHarf_listesi:
                    print("Yalnızca İngilizce harfler girilebilir.\n")
                    continue
                if harf in kullanilmis_harf:
                    print("Bu harf kullanılmış.\n\n\n\n")
                    continue
                else:
                    kullanilmis_harf.append(harf)
                break

            if harf in kelime:
                for i in range(len(kelime)):
                    if kelime[i] == harf:
                        tahmin[i] = harf
                        if harf in SessizHarf_listesi:
                            puan = puan + 2
                        else:
                            puan = puan + 3

            else:
                print("YANLIS!\n\n")
                yanlisHakki = yanlisHakki - 1
                puan = puan - 4

            if "_" not in tahmin:
                print("Tebrikler!!\nPuanınız: {}\nKelime: {}\n\n\n\n".format(puan, kelime))
                break
            if yanlisHakki == 0:
                print("Üzgünüm. Hakkınız bitti.\nPuanınız: {}\nKelime: {}\n\n\n\n".format(puan, kelime))
                break

    else:
        print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
        print("\nDogru degerler girdiginize emin olun!\n")
