

class kisiler():
    #Önemli Detay: Python bu : int ipucunu tek başına zorunlu tutmaz. Kullanıcı metin girse bile kod hata vermez.
    def __init__(self,name,bakiye:int=0): #bakiye default olarak sıfır
        self.name=name
        self.bakiye=bakiye #tür kontrolü
        if type(bakiye) is not int:  #hata fırlatıyoruz.:int zorlayıcı olmadığı için
            raise TypeError("Bakiye tam sayı olmalıdır!")
      
           
#Şartsız raise yazılmaz

    def paraYatir(self,para:int):
        self.bakiye+=para
        return self.bakiye

    def paraCek(self,para:int):
        self.bakiye-=para
        return self.bakiye



k1=kisiler("hasan",1000)
k1.paraYatir(500)
k1.paraCek(200)
print(k1.bakiye)

k2=kisiler("beyza")
k2.paraYatir(600)
print(k2.bakiye)