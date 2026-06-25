angka = int(input("masukan angka yang akan anda masukan : "))

faktorial = 1
w = 1

while w <= angka:
    faktorial *= w
    w += 1
print(f"faktorial dari {angka} adalah {faktorial}")
