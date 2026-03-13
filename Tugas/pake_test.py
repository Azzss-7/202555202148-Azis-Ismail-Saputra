# mulai 
print('MENGHITUNG PENJUMLAHAN 2 BILANGAN YANG DI MASUKAN PENGGUNA')

while True:
    # DELARASI 
    status = ""
    keterangan = ""

    try:
        # input bilangan 
        B1 = float(input('masukan bilangan 1 : '))
        B2 = float(input('masukan bilangan 2 : '))

        # proses penjumlahan 
        hasil = B1 + B2

        # 
        status ='berhasil'
        keterangan = 'berhasil di jumlahkan'

        # output ketika bilangan yang di masukan valid
        print('hasil penjumlahan : ', hasil)
        print('status : ', status)
        print('keterangan : ', keterangan)

    except ValueError:
        print('')
        