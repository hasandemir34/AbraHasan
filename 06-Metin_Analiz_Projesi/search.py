


def arama(kelime:str):
    with open("metin.txt","r",encoding="utf-8") as metin:
        icerik=metin.read()

    icerik=icerik.lower()
    icerik_ayrilmis=icerik.split()
    count=0

    for a in icerik_ayrilmis:
        if kelime==icerik_ayrilmis[a]:
            count+=1

    return count
        



