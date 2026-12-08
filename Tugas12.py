def menu():
    while True:
        print("\n===== SISTEM DATA MAHASISWA =====")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Keluar")

        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid! Silakan coba lagi.")


def tambah_data():
    print("\n===== TAMBAH DATA MAHASISWA =====")

    nim = input("Masukkan NIM  : ")
    nama = input("Masukkan Nama : ")

    try:
        nilai = float(input("Masukkan Nilai: "))

        with open("mahasiswa.txt", "a") as file:
            file.write(f"{nim},{nama},{nilai}\n")

        print("Data mahasiswa berhasil disimpan!")

    except ValueError:
        print("Error! Nilai harus berupa angka.")


def lihat_data():
    print("\n===== DATA MAHASISWA =====")

    try:
        with open("mahasiswa.txt", "r") as file:
            data = file.readlines()

        if len(data) == 0:
            print("Belum ada data mahasiswa.")
            return

        total_nilai = 0
        jumlah_mahasiswa = 0

        print("-" * 55)
        print(f"{'NIM':<15} {'NAMA':<25} {'NILAI':<10}")
        print("-" * 55)

        for baris in data:
            baris = baris.strip()
            nim, nama, nilai = baris.split(",")

            nilai = float(nilai)

            print(f"{nim:<15} {nama:<25} {nilai:<10.2f}")

            total_nilai += nilai
            jumlah_mahasiswa += 1

        print("-" * 55)

        rata_rata = total_nilai / jumlah_mahasiswa

        print(f"Jumlah Mahasiswa : {jumlah_mahasiswa}")
        print(f"Rata-rata Nilai  : {rata_rata:.2f}")

    except FileNotFoundError:
        print("File mahasiswa.txt belum ditemukan.")
        print("Silakan tambahkan data terlebih dahulu.")


# Menjalankan program
menu()