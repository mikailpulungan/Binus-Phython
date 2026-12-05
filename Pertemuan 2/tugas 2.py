usia = int(input("Masukkan usia: "))

if usia < 0:
    print("Usia tidak boleh negatif.")
elif usia <= 1:
    print("Baby")
elif usia <= 3:
    print("Toddler")
elif usia <= 5:
    print("Preschooler")
elif usia <= 12:
    print("Child")
elif usia <= 17:
    print("Teenager")
elif usia <= 21:
    print("Young Adult")
elif usia <= 30:
    print("Pre-adult")
elif usia <= 50:
    print("Adult")
elif usia <= 70:
    print("Pre-elderly")
else:
    print("Elderly")
