
# APLIKASI DAFTAR TUGAS

daftar_tugas = []

while True:
    print("\n===== APLIKASI DAFTAR TUGAS =====")
    print("1. Tambah Tugas")
    print("2. Tampilkan Daftar Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    # Menambahkan tugas
    if pilihan == "1":
        judul = input("Masukkan judul tugas: ")

        if judul.strip() == "":
            print("Error: Judul tugas tidak boleh kosong!")
        else:
            daftar_tugas.append({
                "judul": judul,
                "selesai": False
            })
            print("Tugas berhasil ditambahkan!")

    # Menampilkan daftar tugas
    elif pilihan == "2":
        print("\n--- DAFTAR TUGAS ---")

        if len(daftar_tugas) == 0:
            print("Belum ada tugas.")
        else:
            for i, tugas in enumerate(daftar_tugas, start=1):
                status = "Selesai" if tugas["selesai"] else "Belum selesai"
                print(f"{i}. {tugas['judul']} - {status}")

    # Menandai tugas selesai
    elif pilihan == "3":
        if len(daftar_tugas) == 0:
            print("Belum ada tugas yang tersedia.")
        else:
            for i, tugas in enumerate(daftar_tugas, start=1):
                print(f"{i}. {tugas['judul']}")

            try:
                nomor = int(input("Masukkan nomor tugas: "))

                if 1 <= nomor <= len(daftar_tugas):
                    daftar_tugas[nomor - 1]["selesai"] = True
                    print("Tugas berhasil ditandai selesai!")
                else:
                    print("Nomor tugas tidak ditemukan.")

            except ValueError:
                print("Input harus berupa angka!")

    # Keluar program
    elif pilihan == "4":
        print("Terima kasih telah menggunakan aplikasi!")
        break

    else:
        print("Pilihan tidak valid, silakan coba lagi.")
