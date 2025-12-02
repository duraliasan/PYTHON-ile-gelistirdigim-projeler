import rarfile

sayilar = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
kucukHarfler = ["a", "b", "c", "ç", "d", "e", "f", "g", "ğ", "h", "ı", "i", "j", "k", "l", "m", "n", "o", "ö", "p", "r",
                "s", "ş", "t", "u", "ü", "v", "y", "z", "q", "w", "x"]
buyukHarfler = ["A", "B", "C", "Ç", "D", "E", "F", "G", "Ğ", "H", "I", "İ", "J", "K", "L", "M", "N", "O", "Ö", "P", "R",
                "S", "Ş", "T", "U", "Ü", "V", "Y", "Z", "Q", "W", "X"]
semboller = [".", ":", ",", ";", "`", "'", '"', "<", ">", "|", "!", "£", "#", "+", "$", "½", "%", "&", "{", "/", "[",
             "(", ")", "]", "=", "}", "?", "\\", "*", "-", "_", "/"]

# MinKarakterSayisi = int(input("Minumum Karakter Sayisi"))
# MaxKarakterSayisi = int(input("Maksimum Karakter Sayisi"))
#
# print("(SAYILAR)(KÜÇÜK HARFLER)(BÜYÜK HARFLER)(SEMBOLLER)\nŞifrenin içinde hangi karakter olacağını girin. Örneğin:\n0110 : Sayı yok, Küçük harf var, Büyük harf var, Sembol yok\n0000: Kendi karakterlerinizi girin\nGirdi:  ")
# a, b, c, d = input("Girdi: ").split("")

with rarfile.RarFile("dosya.rar") as dosya:
    dosya.extractall(path="burası/", pwd="sifre")