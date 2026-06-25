film = ["Avatar", "Saw", "The Nun", "Insidious"]
harga_film = [60000, 45000, 50000, 48000]  

print("=== DAFTAR FILM & HARGA ===")
for i in range(len(film)):
    print(f"{i+1}. {film[i]} - Rp{harga_film[i]}")

pilihan = int(input("Pilih nomor film: "))
jumlah_tiket = int(input("Jumlah tiket: "))

harga = harga_film[pilihan-1]
total = jumlah_tiket * harga

print("=== STRUK PEMBELIAN ===")
print(f"Film          : {film[pilihan-1]}")
print(f"Jumlah Tiket  : {jumlah_tiket}")
print(f"Harga/Tiket   : Rp{harga}")
print(f"Total Bayar   : Rp{total}")