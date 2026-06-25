def cek_saldo():   
    global saldo
    print("CEK SALDO")
    print("saldo anda saat ini :",saldo)

def setor_tunai():
    global saldo
    print("SETOR TUNAI")
    setor = int(input("masukkan nominal setor = "))
    saldo += setor
    print("saldo anda saat ini",saldo)
    
def tarik_tunai():
    global saldo
    print("TARIK TUNAI")
    tarik = int(input("masukan nominal tarik ="))
    
    if  tarik > saldo:
        print("saldo anda saat ini = ")
    else:
        saldo -= tarik
        print("keluar program")
        
def keluar():
    print("keluar program")
    
saldo = 1000000

while True:
    print("=== MENU ATM ===")
    print("1. CEK SALDO")
    print("2. SETOR TUNAI")
    print("3. TARIK TUNAI")
    print("4. KELUAR")
     
    menu = int(input("pilih menu ="))
    
    if menu == 1:
        cek_saldo()
    elif menu == 2:
        setor_tunai()
    elif menu == 3:
        tarik_tunai
    elif menu == 4:
        keluar()
        break
    else:
        print("menu belum di temukan")
