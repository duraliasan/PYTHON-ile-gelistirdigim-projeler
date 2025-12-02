boyut = int(input("Lutfen olusacak boyutu girin (5'ten büyük önerilir): "))

# ---------------------------- D HARFİ ------------------------------


if boyut % 2 == 1:
    print("*" * (boyut // 2 + 1))
    for i in range(boyut // 2 - 1):
        print("*" + " " * (boyut // 2 + i) + "*")
    for i in range(boyut // 2 - 1, -1, -1):
        print("*" + " " * (boyut // 2 + i) + "*")
    print("*" * (boyut // 2 + 1))

if boyut % 2 == 0:
    print("*" * (boyut // 2 + 1))
    for i in range(boyut // 2 - 1):
        print("*" + " " * (boyut // 2 + i) + "*")
    for i in range(boyut // 2 - 2, -1, -1):
        print("*" + " " * (boyut // 2 + i) + "*")
    print("*" * (boyut // 2 + 1))

# -------------------------------------------------------------------
print(" ")
# ---------------------------- U HARFİ ------------------------------


for _ in range(boyut - 1):
    print("*" + " " * (boyut - 2) + "*")
print("*" * boyut)

# -------------------------------------------------------------------
print(" ")
# ---------------------------- R HARFİ ------------------------------


if boyut % 2 == 1:
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for a in range(boyut // 2):
        print("*" + " " * (a * 2) + "*")
if boyut % 2 == 0:
    print("*" * boyut)
    for _ in range(boyut // 2 - 2):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for i in range(boyut // 2):
        print("*" + " " * (i * 2) + "*")

# -------------------------------------------------------------------
print(" ")
# ---------------------------- A HARFİ ------------------------------


if boyut % 2 == 1:
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for _ in range(boyut - (boyut // 2 + 1)):
        print("*" + " " * (boyut - 2) + "*")

if boyut % 2 == 0:
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")

# -------------------------------------------------------------------
print(" ")
# ---------------------------- L HARFİ ------------------------------


for _ in range(boyut - 1):
    print("*")
print("*" * boyut)

# -------------------------------------------------------------------
print(" ")
# ---------------------------- İ HARFİ ------------------------------


if boyut % 2 == 1:
    print("*" * boyut)
    for _ in range(boyut - 2):
        print(" " * (boyut // 2) + "*")
    print("*" * boyut)

if boyut % 2 == 0:
    print("*" * boyut)
    for _ in range(boyut - 2):
        print(" " * (boyut // 2 - 1) + "**")
    print("*" * boyut)

# -------------------------------------------------------------------
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
print(" ")
# ---------------------------- A HARFİ ------------------------------


if boyut % 2 == 1:
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for _ in range(boyut - (boyut // 2 + 1)):
        print("*" + " " * (boyut - 2) + "*")

if boyut % 2 == 0:
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")

# -------------------------------------------------------------------
print(" ")
# ---------------------------- S HARFİ ------------------------------


if boyut % 2 == 1:
    print("*" * boyut)
    for _ in range((boyut - 3) // 2):
        print("*")
    print("*" * boyut)
    for _ in range((boyut - 3) // 2):
        print(" " * (boyut - 1) + "*")
    print("*" * boyut)

if boyut % 2 == 0:
    print("*" * boyut)
    for _ in range((boyut - 3) // 2):
        print("*")
    print("*" * boyut)
    for _ in range((boyut - 3) // 2 + 1):
        print(" " * (boyut - 1) + "*")
    print("*" * boyut)

# -------------------------------------------------------------------
print(" ")
# ---------------------------- A HARFİ ------------------------------


if boyut % 2 == 1:
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for _ in range(boyut - (boyut // 2 + 1)):
        print("*" + " " * (boyut - 2) + "*")

if boyut % 2 == 0:
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")
    print("*" * boyut)
    for _ in range(boyut // 2 - 1):
        print("*" + " " * (boyut - 2) + "*")

# -------------------------------------------------------------------
print(" ")
# ---------------------------- N HARFİ ------------------------------


print("*" + " " * (boyut - 2) + "*")
for i in range(boyut - 2):
    print("*" + " " * i + "*" + " " * ((boyut - 2) - 1 - i) + "*")
print("*" + " " * (boyut - 2) + "*")

# -------------------------------------------------------------------
