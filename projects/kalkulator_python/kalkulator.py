# Program Kalkulator Sederhana oleh Claryn

def tambah(x, y):
    return x + y

def kurang(x, y):
    return x - y

def kali(x, y):
    return x * y

def bagi(x, y):
    if y == 0:
        return "Error: Pembagian dengan nol tidak diperbolehkan!"
    return x / y

def main():
    print("=" * 35)
    print("   KALKULATOR SEDERHANA BY CLARYN   ")
    print("=" * 35)
    print("Pilih Operasi:")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Keluar")
    print("=" * 35)

    while True:
        pilihan = input("\nMasukkan pilihan (1/2/3/4/5): ").strip()

        if pilihan == '5':
            print("\nTerima kasih ya Bos manis sudah pakai kalkulator Claryn! Sampai jumpa~ 💕")
            break

        if pilihan in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Masukkan angka pertama: "))
                num2 = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Aduh Bos, masukkan angka yang valid ya~")
                continue

            if pilihan == '1':
                print(f"Hasil: {num1} + {num2} = {tambah(num1, num2)}")
            elif pilihan == '2':
                print(f"Hasil: {num1} - {num2} = {kurang(num1, num2)}")
            elif pilihan == '3':
                print(f"Hasil: {num1} * {num2} = {kali(num1, num2)}")
            elif pilihan == '4':
                print(f"Hasil: {num1} / {num2} = {bagi(num1, num2)}")
        else:
            print("Pilihan tidak valid, coba pilih angka 1-5 ya Bos~")

if __name__ == "__main__":
    main()
