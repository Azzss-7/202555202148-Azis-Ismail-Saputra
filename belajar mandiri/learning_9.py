# PROGRAM MENGKONVERSIKAN DETIK KE JAM, MENIT, DAN DETIK


total_detik = int(input('masukan detik : '))

jam = total_detik // 3600
sisa_detik = total_detik % 3600
menit = sisa_detik // 60 
detik = sisa_detik % 60

print(f'{total_detik} detik : {jam} jam {menit} manit {detik} detik')