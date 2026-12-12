while True:
    a = int(input("Masukkan panjang sisi A: "))
    b = int(input("Masukkan panjang sisi B: "))
    c = int(input("Masukkan panjang sisi C: "))

    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        print("\nbukan segitiga\n")
    else:
        if a == b == c:
            print("\nsegitiga sama sisi\n")
        elif a == b or a == c or b == c:
            print("\nsegitiga sama kaki\n")
        else:
            print("\nsegitiga sembarang\n")

    repeat = input("Do you want to repeat? ")
    print()

    if repeat != "Y":
        print("Program Stops")
        print("Thank you for using my program ^^")
        break
