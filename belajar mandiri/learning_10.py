# menghitung diskon belanja sesui total pembelian

def hitung_diskon(total_pembelian):
    if total_pembelian > 100000:
        diskon : 0.10
    elif total_pembelian > 50000: 
        diskon : 0.5 
    elif total_pembelian > 25000:
        diskon : 0.2 
    else:
        diskon: 0.0

jumlah_diskon = total_pembelian * diskon