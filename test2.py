# M = int(input(' masukan juumlah mahasiswa : '))
# for indeks, in ()

# mahasiswa_1 = int(input(' masuakn nialai mahasiswa : '))
# mahasiswa_2 = int(input(' masuakn nialai mahasiswa : '))
# mahasiswa_3 = int(input(' masuakn nialai mahasiswa : '))
# mahasiswa_4 = int(input(' masuakn nialai mahasiswa : '))

# nilai_rata_rata_mahasiswa = (mahasiswa_1 + mahasiswa_2 + mahasiswa_3 + mahasiswa_4) / 3

# print('nilai rata rata mahasiswa : ', nilai_rata_rata_mahasiswa)

def tahun_kabisat(tahun):
    if tahun % 400 == 0:
        return True
    elif tahun % 100 == 0:
        return False
    elif tahun % 4 == 0:
        return True
    else:
        return False 
tahun = int(input('masukan tahun yang di cek : '))
if tahun_kabisat(tahun):
    print(tahun, 'adalah tahun kabisat')
else:
    print(tahun, 'bukan tahun kabisat')

# r = float(input('masukan jari jari lingkaran : '))

# phi = 3.14
# luas_lingkaran = phi*r*r
# print(f"luas lingkaran adalah : {luas_lingkaran}")    

# p = float(input('masukan panjang : '))
# l = float(input('masukan lebar : '))

# luas_persegi_panjang = p*l
# print(f'luas persegi panjang : {luas_persegi_panjang}')

# while loop
# i = 1
# while i <= 10:
#     print('perulangan ke-', i)
#     i += 1

# i = 2
# while i <= 10:
#     print(i)
#     i +=2

# password = ''

# while password != '1234':
#     password = input('masukan password :')
#     print('password benar')

# uas alpro 

# program menghitung nilai rata rata dari 3 mahasiswa 
# m1 = int(input("masukan nilai mahasiswa 1 :"))
# m2 = int(input("masukan nilai mahasiswa 2 :"))
# m3 = int(input("masukan nilai mahasiswa 3 :"))

# nilai_rata_rata = (m1 + m2 + m3) / 3
# print('nilai rata rata dari 3 mahasiswa adalah : ', nilai_rata_rata)

# program menentukan b=ulan kkabisat 

# def tahun_kabisat(tahun):
#     if tahun % 400 ==0:
#         return True
#     elif tahun % 100 ==0:
#         return False
#     elif tahun % 4 ==0:
#         return True
#     else:
#         return False

# tahun = int(input('masukan tahun yang ingin di cek :'))
# if tahun_kabisat(tahun):
#     print(f'{tahun} adalah tahun kabisat')
# else:
#     print(f'{tahun} adalah bukan tahun kabisat')




        
