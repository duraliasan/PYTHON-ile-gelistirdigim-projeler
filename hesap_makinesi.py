log = open("log.txt", "w")
log.close()


def toplama(x, y):
    return y + x


def cikarma(x, y):
    return x - y


def carpma(x, y):
    return x * y


def bolme(x, y):
    return x / y


def kare_alma(x):
    return x * x


while 1:
    print("\n\n1- Toplama \n2- Cikarma \n3- Carpma \n4- Bolme \n5- Kare Alma \n6- Cikis \n")
    islem = int(input("Islem: "))
    if islem == 1:
        y = int(input(""))
        log = open("log.txt", "a")
        log.write("\n({})".format(y))
        log.close()
        while 1:
            x = int(input("Cikmak isteyince 0(sifir) basınız: "))
            if x == 0:
                log = open("log.txt", "a")
                log.write("=({})".format(toplama(x, y)))
                log.close()
                print(toplama(x, y))
                break
            else:
                log = open("log.txt", "a")
                log.write("+({})".format(x))
                log.close()
                y = toplama(x, y)

    if islem == 2:
        x = int(input(""))
        y = int(input(""))
        log = open("log.txt", "a")
        log.write("\n({})-({})=({})".format(x, y, cikarma(x, y)))
        log.close()
        print(cikarma(x, y))
    if islem == 3:
        x = int(input(""))
        y = int(input(""))
        log = open("log.txt", "a")
        log.write("\n({})*({})=({})".format(x, y, carpma(x, y)))
        log.close()
        print(carpma(x, y))
    if islem == 4:
        x = int(input(""))
        y = int(input(""))
        log = open("log.txt", "a")
        log.write("\n({})/({})=({})".format(x, y, bolme(x, y)))
        log.close()
        print(bolme(x, y))
    if islem == 5:
        x = int(input(""))
        log = open("log.txt", "a")
        log.write("\n({})^2=({})".format(x, kare_alma(x)))
        log.close()
        print(kare_alma(x))
    if islem == 6:
        exit()
