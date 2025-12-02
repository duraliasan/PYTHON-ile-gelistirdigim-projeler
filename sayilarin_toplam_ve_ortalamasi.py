sayiAdedi = int(input("Kaç adet sayiyi toplamak istiyorsunuz?"))
i = 0
toplam = 0
while i < sayiAdedi:
    i += 1
    toplam += int(input("Lutfen {}. sayiyi giriniz:".format(i)))
print("Girdiginiz sayilarin toplami: {}\nGirdiginiz sayilarin ortalamasi: {}".format(toplam, toplam/sayiAdedi))
