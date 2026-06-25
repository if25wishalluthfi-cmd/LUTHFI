antrean = []

def masuk(orang):
    antrean.append(orang)

def keluar():
    if len(antrean) == 0:
        return "Kosong"
    return antrean.pop(0) 

masuk("ucup")
masuk("asep")
masuk("supri")

print(keluar()) 
print(antrean)