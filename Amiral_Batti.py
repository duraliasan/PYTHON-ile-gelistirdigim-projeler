import os
import random

while True:
    print("0 - Cikis\n1 - Oyun\n2 - Gorunur harita")
    oyun_modu = int(input("Isleminizi secin: "))

    if oyun_modu == 0:
        print("Iyi oyundu.")
        break

    elif oyun_modu == 1:
        boyut = int(input("Oyun alani kac birim olsun? (En az 10 birim): "))
        os.system("cls")

        if boyut < 10:
            print("Oyun alani en az 10 birim buyuklugunde olmali.")
            continue

        oyun_alani = [["?"]*boyut]*boyut

    elif oyun_modu == 2:
        boyut = int(input("Oyun alani kac birim olsun? (En az 10 birim): "))
        os.system("cls")
        oyun_alani = []

        if boyut < 10:
            print("Oyun alani en az 10 birim buyuklugunde olmali.")
            continue

        for _ in range(boyut):
            oyun_alani.append(["*"]*boyut)

        oyun_alani[random.randint(0, boyut - 1)][random.randint(0, boyut - 1)] = "X"
        while True:
            sutun = random.randint(0, boyut - 1)
            satir = random.randint(0, boyut - 1)
            if sutun - 2 >= 0 or sutun + 2 <= 9 or satir - 2 >= 0 or satir + 2 <= 9:
                if oyun_alani[sutun][satir] == "X" or oyun_alani[sutun][satir + 2] == "X" or oyun_alani[sutun + 2][satir] == "X" or oyun_alani[sutun + 1][satir] == "X" or oyun_alani[sutun][satir + 1] == "X":
                    if oyun_alani[sutun][satir - 2] == "X" or oyun_alani[sutun - 2][satir] == "X" or oyun_alani[sutun - 1][satir] == "X" or oyun_alani[sutun][satir - 1] == "X":
                        oyun_alani[sutun][satir] = "X"
                        oyun_alani[sutun + 1][satir] = "X"
                        oyun_alani[sutun - 1][satir] = "X"


        print(oyun_alani)

    else:
        print("Dogru degerler giriniz.")