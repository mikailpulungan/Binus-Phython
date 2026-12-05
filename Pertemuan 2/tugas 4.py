a = int(input("Masukkan panjang sisi a: "))
b = int(input("Masukkan panjang sisi b: "))
c = int(input("Masukkan panjang sisi c: "))
  #SEGITIGA 
if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
    print("bukan segitiga")
else:
    if a == b == c:
        print("segitiga sama sisi")
    elif a == b or a == c or b == c:
        print("segitiga sama kaki")
    else:
        print("segitiga sembarang")
