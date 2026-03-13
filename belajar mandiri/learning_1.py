# program membuat kalkulator sederhana 
print(22*'=')
print('KALKULATOR SEDERHANA')
print(22*'=' + '/n')

B1 = float(input('masukan bilangan 1 : '))
operator = input('operator (+,-,*,/) : ')
B2 = float(input('masukan bilangan 2 : '))

# percabangan 
if operator == '+':
    hasil = B1 + B2
    print('hasil : ', hasil)

elif operator == '-':
    hasil = B1 - B2
    print('hasil : ', hasil)

elif operator == '*':
    hasil = B1 * B2
    print('hasil : ', hasil)

elif operator == '/':
    hasil = B1 / B2
    print('hasil : ', hasil)

else:
    print('tolong masukan angka yang benar')

print(20*'=')
print('PROGRAM SELESAI')
print(20*'=')