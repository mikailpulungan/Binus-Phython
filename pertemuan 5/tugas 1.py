def print_header(name: str = "MIKAIL TAUHID", origin: str = "BINTARO - TANGERANG SELATAN") -> None:
    """Fungsi (setara void) untuk mencetak nama dan asal di bagian atas program."""
    print(name)
    print(origin)
    print()


def calculate_operations(a: float = 5, b: float = 5) -> tuple[float, float, float | None, float, float | None]:
    """Mengembalikan hasil +, -, /, *, dan % dengan 2 parameter bernilai awal."""
    addition = a + b
    subtraction = a - b
    division = (a / b) if b != 0 else None
    multiplication = a * b
    modulus = (a % b) if b != 0 else None
    return addition, subtraction, division, multiplication, modulus


def format_number(value: float) -> str:
    """Menampilkan bilangan bulat tanpa .0 jika memang bulat."""
    return str(int(value)) if value.is_integer() else str(value)


def main() -> None:
    print_header("MIKAIL TAUHID", "BINTARO - TANGERANG SELATAN")

    while True:
        menu = input("Masukkan  (+|-|/|*|%|stop): ").strip().lower()

        if menu == "stop":
            print("Program stopped. Thank you for using my program.")
            break

        if menu not in {"+", "-", "/", "*", "%"}:
            print("Menu tidak valid. Pilih +, -, /, *, %, atau stop.")
            continue

        try:
            val1_raw = input("Masukkan Nilai 1: ").strip()
            val2_raw = input("Masukkan Nilai 2: ").strip()
            a = float(val1_raw) if val1_raw != "" else 5.0
            b = float(val2_raw) if val2_raw != "" else 5.0
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
            continue

        add, sub, div, mul, mod = calculate_operations(a, b)
        s_a = format_number(a)
        s_b = format_number(b)

        if menu == "+":
            print(f"Hasil addition {s_a} + {s_b} is {format_number(add)}")
        elif menu == "-":
            print(f"Hasil subtraction {s_a} - {s_b} is {format_number(sub)}")
        elif menu == "/":
            if div is None:
                print(f"Hasil division {s_a} / {s_b} is undefined (division by zero)")
            else:
                print(f"Hasil division {s_a} / {s_b} is {format_number(div)}")
        elif menu == "*":
            print(f"Hasil multiplication {s_a} * {s_b} is {format_number(mul)}")
        elif menu == "%":
            if mod is None:
                print(f"Hasil modulus {s_a} % {s_b} is undefined (division by zero)")
            else:
                print(f"Hasil modulus {s_a} % {s_b} is {format_number(mod)}")

        print()


if __name__ == "__main__":
    main()
