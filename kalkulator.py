def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol")
    return a / b

def pangkat(a, b):
    return a ** b

def tampilkan_menu():
    print("\n=== KALKULATOR SEDERHANA ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Pangkat")
    print("6. Keluar")

def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi (1-6): ")

        if pilihan == "6":
            print("Terima kasih! Program selesai.")
            break

        if pilihan not in ("1", "2", "3", "4", "5"):
            print("Pilihan tidak valid. Coba lagi.")
            continue

        try:
            a = float(input("Masukkan angka pertama: "))
            b = float(input("Masukkan angka kedua: "))
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
            continue

        if pilihan == "1":
            print(f"Hasil: {a} + {b} = {tambah(a, b)}")
        elif pilihan == "2":
            print(f"Hasil: {a} - {b} = {kurang(a, b)}")
        elif pilihan == "3":
            print(f"Hasil: {a} * {b} = {kali(a, b)}")
        elif pilihan == "4":
            try:
                print(f"Hasil: {a} / {b} = {bagi(a, b)}")
            except ValueError as e:
                print(f"Error: {e}")
        elif pilihan == "5":
            print(f"Hasil: {a} ^ {b} = {pangkat(a, b)}")

if __name__ == "__main__":
    main()
