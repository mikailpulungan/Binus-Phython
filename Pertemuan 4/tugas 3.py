while True:
    num = int(input("Enter any number: "))

    if num % 2 == 0:
        print(f"The number {num} is even")
    else:
        print(f"The number {num} is odd")

    repeat = input("Do you want to repeat? ")

    if repeat != "Y":
        print("\nProgram Stops")
        print("Thank you for using my program ^^")
        break
