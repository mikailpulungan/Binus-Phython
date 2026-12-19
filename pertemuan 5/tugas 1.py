def header(nama="MIKAIL TAUHID", asal="BINTARO - TANGERANG SELATAN"):
    print(nama)
    print(asal)
    print()

def tambah(nilai1=1, nilai2=1):
    return nilai1 + nilai2

def kurang(nilai1=1, nilai2=1):
    return nilai1 - nilai2

def bagi(nilai1=1, nilai2=1):
    return nilai1 / nilai2 if nilai2 != 0 else "undefined"

def kali(nilai1=1, nilai2=1):
    return nilai1 * nilai2

def modulus(nilai1=1, nilai2=1):
    return nilai1 % nilai2 if nilai2 != 0 else "undefined"

header()

while True:
    menu = input("Masukkan (+|-|/|*|%|stop): ").strip().lower()
    if menu == "stop":
        print("Program stopped. Thank you for using my program.")
        break

    a = float(input("Masukkan Nilai 1: "))
    b = float(input("Masukkan Nilai 2: "))

    if menu == "+":
        print(f"Hasil addition {a} + {b} is {tambah(a, b)}")
    elif menu == "-":
        print(f"Hasil subtraction {a} - {b} is {kurang(a, b)}")
    elif menu == "/":
        print(f"Hasil division {a} / {b} is {bagi(a, b)}")
    elif menu == "*":
        print(f"Hasil multiplication {a} * {b} is {kali(a, b)}")
    elif menu == "%":
        print(f"Hasil modulus {a} % {b} is {modulus(a, b)}")
    else:
        print("Menu tidak valid.")
