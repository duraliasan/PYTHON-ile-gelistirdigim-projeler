def decimal2binary(decimal):
    if decimal == 0:
        return "0"
    if decimal == 1:
        return "1"
    if decimal > 1:
        return decimal2binary(int(decimal / 2)) + str(decimal % 2)

def binary2decimal(binary):
    if binary == "":
        return 0
    return int(binary[-1]) + 2 * binary2decimal(binary[:-1])

while True:
    print("0-Exit\n1-Binary2Decimal\n2-Decimal2Binary \n")
    select = int(input("Select: "))

    if select != 0 and select != 1 and select != 2:
        print("\nIts not true!\n")
        continue

    elif select == 0:
        break

    elif select == 1:
        while True:
            binary = input("Binary:  ")
            if any(char not in "01" for char in binary):
                print("ONLY 0(zero) and 1(one)")
                continue
            else:
                print("Decimal: " + str(binary2decimal(binary)))
                break

    elif select == 2:
        while True:
            decimal = int(input("Decimal: "))
            if decimal < 0:
                print("Enter positive number!")
                continue
            print("Binary:  " + decimal2binary(decimal))
            break
