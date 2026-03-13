# mengurutkan 3 nilai tertinggi dari angka yang di input
print(45*'=')
print('PRONGRAM MENGURUTKAN ANGKA DARI YANG TERTINGGI')
print(45*'=')
angka_list = list(map(float,input('masukan 3 angka (di pisah dengan spasi) : ').split()))

# mengurutkan angka 
angka_list.sort(reverse=True)

# mengambil 3 nilai tertinggi 
urutan_dari_tertinggi = angka_list[:3]

print('urutan angka dari yang tertinggi : ',urutan_dari_tertinggi)