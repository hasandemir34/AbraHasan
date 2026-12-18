

with open("dosya.txt","w",encoding="utf-8") as dosya: #bu sadece yazma old. için okuyamıyom
    dosya.write("hasan babuş \n")

with open("dosya.txt", "a", encoding="utf-8") as dosya:
    dosya.write("alemin kralı abra\n")
    
   
with open("dosya.txt", "r", encoding="utf-8") as dosya:
    print(dosya.read())


#"x" modu (Exclusive Creation), dosyayı yalnızca o isimde bir dosya daha önce hiç oluşturulmamışsa sıfırdan açar
#  ve yazar; dosya zaten varsa mevcut veriyi korumak için FileExistsError hatası fırlatır.