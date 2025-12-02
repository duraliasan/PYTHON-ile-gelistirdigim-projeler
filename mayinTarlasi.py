import random
import os


# ------------------------------------------------------------------------------------
def EkranTemizleme():
    os.system('cls' if os.name == 'nt' else 'clear')


# ------------------------------------------------------------------------------------
# -------------------------------MAYIN TARLASI----------------------------------------
def AcikMayinTarlasi(boyut, mayin_sayisi):
    mayin = [[0 for _ in range(boyut)] for _ in range(boyut)]
    for _ in range(mayin_sayisi):
        while True:
            satir = random.randint(0, boyut - 1)
            sutun = random.randint(0, boyut - 1)
            if mayin[sutun][satir] != "X":
                mayin[sutun][satir] = "X"
                break
        if 0 <= satir <= boyut - 1 and 0 <= sutun <= boyut - 2:
            if mayin[sutun + 1][satir] != "X":
                mayin[sutun + 1][satir] += 1
        if 1 <= satir <= boyut - 1 and 1 <= sutun <= boyut - 1:
            if mayin[sutun - 1][satir - 1] != "X":
                mayin[sutun - 1][satir - 1] += 1
        if 0 <= satir <= boyut - 2 and 0 <= sutun <= boyut - 2:
            if mayin[sutun + 1][satir + 1] != "X":
                mayin[sutun + 1][satir + 1] += 1
        if 1 <= satir <= boyut - 1 and 0 <= sutun <= boyut - 1:
            if mayin[sutun][satir - 1] != "X":
                mayin[sutun][satir - 1] += 1
        if 1 <= satir <= boyut - 1 and 0 <= sutun <= boyut - 2:
            if mayin[sutun + 1][satir - 1] != "X":
                mayin[sutun + 1][satir - 1] += 1
        if 0 <= satir <= boyut - 2 and 1 <= sutun <= boyut - 1:
            if mayin[sutun - 1][satir + 1] != "X":
                mayin[sutun - 1][satir + 1] += 1
        if 0 <= satir <= boyut - 1 and 1 <= sutun <= boyut - 1:
            if mayin[sutun - 1][satir] != "X":
                mayin[sutun - 1][satir] += 1
        if 0 <= satir <= boyut - 2 and 0 <= sutun <= boyut - 1:
            if mayin[sutun][satir + 1] != "X":
                mayin[sutun][satir + 1] += 1
    return mayin


# ------------------------------------------------------------------------------------
# -----------------------------OYUN BITTI---------------------------------------------
def GameOver(puan):
    while True:
        game_over = input("\nTekrar oynamak ister misiniz? (Y/N): ").upper()
        if game_over == "Y":
            puan = 0
            EkranTemizleme()
            break
        elif game_over == "N":
            EkranTemizleme()
            print("\n\t!!!Oyun Bitti!!!")
            exit()


# ------------------------------------------------------------------------------------
# ---------------------------BILGI ALMA-----------------------------------------------
while True:
    while True:
        boyut = int(input("Istenilen oyun alanini giriniz.(Alan a*a seklinde olup en az 10 girmeniz istenmektedir.): "))
        if boyut < 10:
            EkranTemizleme()
            print("\nYanlis deger girdiniz. Tekrar deneyin.")
        else:
            mayin_sayisi = int(boyut ** 2 * 3 // 10)
            puan = 0
            break
    while True:
        oyun_modu = input("\nHangi oyun modu olsun istersiniz?\n(1)Acik oyun modu\n(2)Kapali oyun modu\nSecim: ")
        # ------------------------------------------------------------------------------------
        # --------------------------ACIK MOD--------------------------------------------------
        if oyun_modu == "1":
            print("\tAcik Oyun Modu\n")
            for satir in AcikMayinTarlasi(boyut, mayin_sayisi):
                print(" ".join(str(i) for i in satir))
            GameOver(puan)
            break
        # ------------------------------------------------------------------------------------
        # --------------------------KAPALI MOD------------------------------------------------
        elif oyun_modu == "2":
            mayin_tarlasi = [["?" for _ in range(boyut)] for _ in range(boyut)]
            mayin_tarama_ekrani = AcikMayinTarlasi(boyut, mayin_sayisi)
            print("\n\tIyi Sanslar\n")
            while True:
                for x in mayin_tarlasi:
                    print(" ".join(str(i) for i in x))
                satir = int(input("\nSatir (1-{}): ".format(boyut))) - 1
                sutun = int(input("Sutun (1-{}): ".format(boyut))) - 1
                EkranTemizleme()
                if satir < 0 or satir > boyut - 1 or sutun < 0 or sutun > boyut - 1:
                    EkranTemizleme()
                    print("Lutfen doğru degerler giriniz.\n")
                    continue
                puan += 1
                if mayin_tarama_ekrani[satir][sutun] == "X":
                    EkranTemizleme()
                    print("\n\t!!! KAYBETTINIZ. PUAN:{} !!!\n".format(puan))
                    for x in mayin_tarama_ekrani:
                        print(" ".join(str(i) for i in x))
                    GameOver(puan)
                    break
                else:
                    if mayin_tarlasi[satir][sutun] != "?":
                        puan -= 1
                        EkranTemizleme()
                        print("Bu hucreyi daha once sectiniz. Tekrar deneyin.")
                        continue
                    mayin_tarlasi[satir][sutun] = mayin_tarama_ekrani[satir][sutun]
                    if puan == boyut * boyut - mayin_sayisi:
                        EkranTemizleme()
                        print("TEBRIKLER KAZANDINIZ. PUAN:{}\n".format(puan))
                        for x in mayin_tarama_ekrani:
                            print(" ".join(str(i) for i in x))
                        GameOver(puan)
                        break
            break
        # ------------------------------------------------------------------------------------
        else:
            print("Yanlis deger girdiniz. Tekrar deneyin.")
# ------------------------------------------------------------------------------------
