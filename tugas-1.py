data = []

def tambah_data():
    id_data = int(input("Masukkan ID: "))
    nama = input("Masukkan Nama: ")
    kelas = input("Masukkan Kelas: ")

    data_baru = {
        "id": id_data,
        "nama": nama,
        "kelas": kelas
    }

    data.append(data_baru)
    print("✅ Data berhasil ditambahkan\n")


def tampil_data():
    if len(data) == 0:
        print("⚠️ Data masih kosong\n")
        return

    print("\n=== DATA SISWA ===")
    for d in data:
        print(f"ID    : {d['id']}")
        print(f"Nama  : {d['nama']}")
        print(f"Kelas : {d['kelas']}")
        print("-" * 20)
    print()


def ubah_data():
    id_cari = int(input("Masukkan ID yang ingin diubah: "))

    for d in data:
        if d["id"] == id_cari:
            d["nama"] = input("Masukkan nama baru: ")
            d["kelas"] = input("Masukkan kelas baru: ")
            print("✅ Data berhasil diubah\n")
            return

    print("❌ Data tidak ditemukan\n")


def hapus_data():
    id_hapus = int(input("Masukkan ID yang ingin dihapus: "))

    for d in data:
        if d["id"] == id_hapus:
            data.remove(d)
            print("✅ Data berhasil dihapus\n")
            return

    print("❌ Data tidak ditemukan\n")


while True:
    print("=== MENU ===")
    print("1. Tambah data")
    print("2. Tampilkan data")
    print("3. Ubah data")
    print("4. Hapus data")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_data()
    elif pilihan == "2":
        tampil_data()
    elif pilihan == "3":
        ubah_data()
    elif pilihan == "4":
        hapus_data()
    elif pilihan == "0":
        print("👋 Program selesai")
        break
    else:
        print("❌ Pilihan tidak valid\n")