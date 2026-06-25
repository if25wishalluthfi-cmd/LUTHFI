saldo = 12000000 

print("Selamat datang di ATM SULTHON")
print("Saldo awal:", saldo)

while True:
    print("=== MENU ===")
    print("1. Setor tunai")
    print("2. Tarik tunai")
    print("3. Keluar")
    
    pilih = input("Pilih menu (1/2/3): ")

    if pilih == "1":
        setor = int(input("Masukkan uang yang disetor: "))
        if setor > 0:
            saldo = saldo + setor
            print("Setor berhasil. Saldo sekarang:", saldo)
        else:
            print("Nominal harus lebih dari 0")

    elif pilih == "2":
        tarik = int(input("Masukkan uang yang ditarik: "))
        if tarik > 0 and tarik <= saldo:
            saldo = saldo - tarik
            print("Tarik berhasil. Saldo sekarang:", saldo)
        elif tarik > saldo:
            print("Saldo tidak cukup!")
        else:
            print("Nominal harus lebih dari 0")

    elif pilih == "3":
        print("Terima kasih, sampai jumpa!")
        break

    else:
        print("Pilihan salah, coba lagi")