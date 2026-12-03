
# Fitur validasi judul tugas

def validasi_tugas(judul):
    if judul.strip() == "":
        print("Judul tugas tidak boleh kosong!")
        return False
    else:
        print("Judul tugas valid!")
        return True


# Fitur status selesai

def status_tugas():
    selesai = input("Apakah tugas sudah selesai? (y/n): ")

    if selesai.lower() == "y":
        print("Status: Selesai")
    else:
        print("Status: Belum selesai")


judul = input("Masukkan judul tugas: ")

if validasi_tugas(judul):
    status_tugas()
