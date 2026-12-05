print("""
Menu Konversi Suhu
1. Celsius to Fahrenheit
2. Celsius to Kelvin
3. Fahrenheit to Celsius
4. Fahrenheit to Kelvin
5. Kelvin to Celsius
6. Kelvin to Fahrenheit
""")
menu = int(input("Masukkan angka:"))

match menu:
  case 1: # Celcius ke Fahrenheit
      suhu = int(input("Masukkan Suhu dalam Celcius: "))
      hasil = (9/5 * suhu) + 32
      print ("Suhu hasil konversinya adalah", hasil, "°F")
  case 2: # Celcius ke Kelvin
      suhu = int(input("Masukkan Suhu dalam Celcius: "))
      hasil = suhu + 273
      print ("Suhu hasil konversinya adalah", hasil, "K")
  case 3: # Fahrenheit ke Celcius
      suhu = int(input("Masukkan Suhu dalam Fahrenheit: "))
      hasil = 5/9 * (suhu - 32)
      print ("Suhu hasil konversinya adalah", hasil, "°C")
  case 4: # Fahrenheit ke Kelvin
      suhu = int(input("Masukkan Suhu dalam Fahrenheit: "))
      hasil = 5/9 * (suhu - 32) + 273
      print ("Suhu hasil konversinya adalah", hasil, "K") 
  case 5: # Kelvin ke Celcius
      suhu = int(input("Masukkan Suhu dalam Kelvin: "))
      hasil = suhu - 273
      print ("Suhu hasil konversinya adalah", hasil, "°C") 
  case 6: # Kelvin ke Fahrenheit
      suhu = int(input("Masukkan Suhu dalam Kelvin: "))
      hasil = 9/5 * (suhu - 273) + 32
      print ("Suhu hasil konversinya adalah", hasil, "°F") 
    
