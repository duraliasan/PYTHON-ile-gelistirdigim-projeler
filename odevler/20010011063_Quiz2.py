def toplama(a, b):
    with open("sonuclar.txt" , "a") as dosya:
        dosya.write(a + "+" + b + "=" + str(int(a) + int(b)) + "\n")

def cikarma(a, b):
    with open("sonuclar.txt" , "a") as dosya:
        dosya.write(a + "-" + b + "=" + str(int(a) - int(b)) + "\n")

def carpma(a, b):
    with open("sonuclar.txt" , "a") as dosya:
        dosya.write(a + "*" + b + "=" + str(int(a) * int(b)) + "\n")

def bolme(a, b):
    with open("sonuclar.txt" , "a") as dosya:
        dosya.write(a + "/" + b + "=" + str(int(a) / int(b)) + "\n")

def usalma(a, b):
    with open("sonuclar.txt" , "a") as dosya:
        dosya.write(a + "^" + b + "=" + str(int(a) ** int(b)) + "\n")




dosya = open("islemler.txt", "r")
liste = []

while True:
    x = dosya.readline()
    if x == "":
        break
    liste.append(x)
dosya.close()

for i in liste:
    if "+" in i:
        a, b = i.split("+")
        toplama(a,b)
    elif "-" in i:
        a, b = i.split("-")
        cikarma(a,b)
    elif "*" in i:
        a, b = i.split("*")
        carpma(a,b)
    elif "/" in i:
        a, b = i.split("/")
        bolme(a,b)
    elif "^" in i:
        a, b = i.split("^")
        usalma(a,b)

