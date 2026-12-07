

def metinekle(cümle: str):
    with open("metin.txt", "a+", encoding="utf-8") as metin: #append + yoksa oluştur
        metin.write("\n" + cümle)
