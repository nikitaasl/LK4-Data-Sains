mahasiswa = {}

def tambah_mahasiswa():
    nim = input("Masukkan NIM: ")
    if nim in mahasiswa:
        print("Error: NIM sudah terdaftar!")
        return
    nama = input("Masukkan Nama: ")
    prodi = input("Masukkan Prodi: ")
    try:
        ipk = float(input("Masukkan IPK: "))
        if ipk < 0 or ipk > 4:
            print("Error: IPK harus antara 0.0 sampai 4.0")
            return
    except ValueError:
        print("Error: IPK harus berupa angka")
        return
    mahasiswa[nim] = {"Nama": nama, "Prodi": prodi, "IPK": ipk}
    print("Mahasiswa berhasil ditambahkan!")

def tampilkan_semua():
    if not mahasiswa:
        print("Belum ada data mahasiswa.")
        return
    print("\nData Mahasiswa:")
    for nim, data in mahasiswa.items():
        print(f"NIM: {nim}, Nama: {data['Nama']}, Prodi: {data['Prodi']}, IPK: {data['IPK']}")
    print()

def cari_mahasiswa():
    nim = input("Masukkan NIM yang dicari: ")
    if nim in mahasiswa:
        data = mahasiswa[nim]
        print(f"NIM: {nim}, Nama: {data['Nama']}, Prodi: {data['Prodi']}, IPK: {data['IPK']}")
    else:
        print("Mahasiswa dengan NIM tersebut tidak ditemukan.")

def hapus_mahasiswa():
    nim = input("Masukkan NIM yang akan dihapus: ")
    if nim in mahasiswa:
        del mahasiswa[nim]
        print("Data mahasiswa berhasil dihapus.")
    else:
        print("Mahasiswa dengan NIM tersebut tidak ditemukan.")

def main():
    while True:
        print("\nMenu:")
        print("1. Tambah Mahasiswa")
        print("2. Tampilkan Semua Mahasiswa")
        print("3. Cari Mahasiswa berdasarkan NIM")
        print("4. Hapus Mahasiswa berdasarkan NIM")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")
        
        if pilihan == "1":
            tambah_mahasiswa()
        elif pilihan == "2":
            tampilkan_semua()
        elif pilihan == "3":
            cari_mahasiswa()
        elif pilihan == "4":
            hapus_mahasiswa()
        elif pilihan == "5":
            print("Keluar dari program...")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()