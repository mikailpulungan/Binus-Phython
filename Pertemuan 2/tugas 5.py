a = int(input("Masukkan nilai A: "))
b = int(input("Masukkan nilai B: "))
c = int(input("Masukkan nilai C: "))

if a == 0:
    print("Ini bukan persamaan kuadrat")
else:
    persamaan = f"{a}x^2 + {b}x + {c} = 0"
    d = (b ** 2) - (4 * a * c)

    if d > 0:
        akar_d = d ** 0.5
        x1 = (-b + akar_d) / (2 * a)
        x2 = (-b - akar_d) / (2 * a)
        print("Ini memiliki akar yang berbeda")
        print(f"Persamaan kuadrat: {persamaan}")
        print(f"Diskriminan: {d}")
        print(f"x1 = {x1}")
        print(f"x2 = {x2}")
    elif d < 0:
        print("Ini memiliki akar imajiner")
        print(f"Persamaan kuadrat: {persamaan}")
        print(f"Diskriminan: {d}")
        print("Rumus akar x1 = (-b + sqrt(b^2 - 4ac)) / (2a)")
        print("Rumus akar x2 = (-b - sqrt(b^2 - 4ac)) / (2a)")
    else:
        x1 = -b / (2 * a)
        print("Ini memiliki akar ganda")
        print(f"Persamaan kuadrat: {persamaan}")
        print(f"Diskriminan: {d}")
        print(f"x1 = {x1}")
