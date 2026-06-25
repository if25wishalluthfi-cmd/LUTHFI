masukan_angka = int(input("masukan nilai angka :"))

def cek_angka (angka):
    match angka :
        case angka if angka > 0:
            print("positif")
        case angka if angka < 0:
            print("negatif")
        case angka if angka == 0:
            print("Nol")

cek_angka(masukan_angka)