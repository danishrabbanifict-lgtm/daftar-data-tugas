
daftar_tugas = []

# Fitur menambahkan tugas
def tambah_tugas():
    judul = input("Masukkan judul tugas: ")

    if judul.strip() == "":
        print("Judul tidak boleh kosong!")
    else:
        daftar_tugas.append(judul)
        print("Tugas berhasil ditambahkan!")

# Fitur menampilkan tugas
def tampilkan_tugas():
    print("\nDAFTAR TUGAS")

    if len(daftar_tugas) == 0:
        print("Belum ada tugas.")
    else:
        for nomor, tugas in enumerate(daftar_tugas, 1):
            print(nomor, tugas)

tambah_tugas()
tampilkan_tugas()
