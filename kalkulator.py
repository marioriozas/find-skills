from typing import Callable


def tambah(a: float, b: float) -> float:
    return a + b


def kurang(a: float, b: float) -> float:
    return a - b


def kali(a: float, b: float) -> float:
    return a * b


def bagi(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol")
    return a / b


def pangkat(a: float, b: float) -> float:
    return a ** b


OPERASI: dict[str, tuple[str, str, Callable[[float, float], float]]] = {
    "1": ("Tambah", "+", tambah),
    "2": ("Kurang", "-", kurang),
    "3": ("Kali", "*", kali),
    "4": ("Bagi", "/", bagi),
    "5": ("Pangkat", "^", pangkat),
}


def tampilkan_menu() -> None:
    print("\n=== KALKULATOR SEDERHANA ===")
    for kode, (nama, _, _) in OPERASI.items():
        print(f"{kode}. {nama}")
    print("6. Keluar")


def baca_angka(prompt: str) -> float:
    return float(input(prompt))


def main() -> None:
    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi (1-6): ")

        if pilihan == "6":
            print("Terima kasih! Program selesai.")
            break

        if pilihan not in OPERASI:
            print("Pilihan tidak valid. Coba lagi.")
            continue

        try:
            a = baca_angka("Masukkan angka pertama: ")
            b = baca_angka("Masukkan angka kedua: ")
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
            continue

        nama, simbol, operasi = OPERASI[pilihan]
        try:
            hasil = operasi(a, b)
            print(f"Hasil: {a} {simbol} {b} = {hasil}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
