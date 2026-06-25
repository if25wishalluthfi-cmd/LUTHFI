saldo = 50000
tarik = int(input("masukan jumlah tarikan :"))

if tarik <= 10000 :
    print("limit saldo")
elif saldo > tarik:
    saldo_akhir = saldo - tarik
    print("saldo akhir:",saldo_akhir)
else:
    print("saldo kurang")