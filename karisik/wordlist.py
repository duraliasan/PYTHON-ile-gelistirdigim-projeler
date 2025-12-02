liste = ["suleyman", "Suleyman", "sah", "Sah", "0", "1", "2", "3", "."]
kelime = []
with open("wordlist.txt", "a") as dosya:
    for i in liste:
        for q in liste:
            kelime.append(i + q)
            dosya.write(i + q + "\n")
    for _ in range(7):
        for i in kelime:
            for q in liste:
                kelime.append(i + q)
                dosya.write(i + q + "\n")

print("Bitti")
