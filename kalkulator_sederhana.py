def hitung_rata_rata(angka_list):
    return sum(angka_list) / len(angka_list)

def hitung_max(angka_list):
    return max(angka_list)

def hitung_min(angka_list):
    return min(angka_list)

def hitung_jumlah(angka_list):
    return len(angka_list)

def hitung_genap_ganjil(angka_list):
    genap = sum(1 for x in angka_list if x % 2 == 0)
    ganjil = sum(1 for x in angka_list if x % 2 != 0)
    return genap, ganjil

def main():
    try:
        input_str = input("Masukkan daftar angka (pisahkan dengan koma): ")
        angka_list = [float(x.strip()) for x in input_str.split(',')]

        rata_rata = hitung_rata_rata(angka_list)
        maksimum = hitung_max(angka_list)
        minimum = hitung_min(angka_list)
        jumlah = hitung_jumlah(angka_list)
        genap, ganjil = hitung_genap_ganjil(angka_list)

        print("\nHasil Statistik:")
        print(f"Rata-rata: {rata_rata}")
        print(f"Maksimum: {maksimum}")
        print(f"Minimum: {minimum}")
        print(f"Jumlah angka: {jumlah}")
        print(f"Angka genap: {genap}")
        print(f"Angka ganjil: {ganjil}")

    except ValueError:
        print("Error: Pastikan input berupa angka yang dipisahkan koma!")

if __name__ == "__main__":
    main()