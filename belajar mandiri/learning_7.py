# menentukan tahun kabisat

tahun = int(input('MASUKAN TAHUN YG INGIN DI CEK : '))

# proses penentuan (sesui rumus)
if tahun / 400 == 0 and tahun / 4 == 0 != 100:
    print('TAHUN ANDA ADALAH : TAHUN KABISAT')
else:
    print('TAHUN ANDA ADALAH : BUKAN TAHUN KABISAT')
