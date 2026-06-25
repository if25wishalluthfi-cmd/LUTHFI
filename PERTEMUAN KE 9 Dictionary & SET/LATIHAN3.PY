
jadwal = {
    "Argo Bromo": 350000,
    "Gajayana": 400000,
    "Sancaka": 250000
}

nama = input("Masukkan nama pembeli: ")
print("=== DAFTAR KERETA ===")
for kereta, harga in jadwal.items():
    print(f"{kereta}: Rp{harga: }")

pilih = input("Masukkan nama kereta yang dipilih: ")

if pilih in jadwal:
    jumlah = int(input("Masukkan jumlah tiket: "))
    
    total = jadwal[pilih] * jumlah
    
 
    print("=== STRUK PEMBELIAN ===")
    print(f"Nama Pembeli: {nama}")
    print(f"Kereta: {pilih}")
    print(f"Jumlah Tiket: {jumlah}")
    print(f"Total Harga: Rp{total:,}")
else:
    print("Maaf, kereta tidak tersedia!")