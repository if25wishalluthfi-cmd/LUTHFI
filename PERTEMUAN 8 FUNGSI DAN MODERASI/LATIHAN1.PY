def hitung_diskon(harga,diskon):
    return harga * (1 - diskon /100)

harga_awal = 200000
diskon = 25

harga_akhir = hitung_diskon(harga_awal,diskon)
print("harga sesudah diskon",harga_akhir)
