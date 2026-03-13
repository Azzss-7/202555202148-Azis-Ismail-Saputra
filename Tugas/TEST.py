#Mulai program
print("PROGRAM PENJUMLAHAN DUA BILANGAN")

while True:
    # deklarasi variabel
    status = ""
    pesan = ""

    try:
        # Input dua bilangan
        Bilangan1 = float(input("Masukan bilangan pertama: "))
        Bilangan2 = float(input("Masukan bilangan kedua: "))

        # Proses penjumlahan
        hasil = Bilangan1 + Bilangan2

        # Jika berhasil, ubah status dan pesan
        status = "berhasil"
        pesan = "penjumlahan berhasil"

        # Tampilkan hasil
        print("\nHasil penjumlahan =", hasil)
        print("status:", status)
        print("pesan:", pesan)

        break

    except ValueError:
        # Jika input bukan angka, tampilkan pesan gagal
        status = "gagal"
        pesan = "Input tidak valid! Hanya boleh angka."
        print("\nStatus:", status)
        print("pesan", pesan)
        print("Silahkan coba lagi...\n")

# Akhiri program
print("=== Program Selesai ===")