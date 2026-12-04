import zmq
import json
import signal
signal.signal(signal.SIGINT,signal.SIG_DFL)


#sunucu bağlantısı hazır
context=zmq.Context() #bununla yol açtık
socket=context.socket(zmq.REP) #bununla yola girdik
socket.bind("tcp://127.0.0.1:5555")
print("sunucu hazır")


while True:

    gelen=socket.recv_json()


    if gelen["islem"]=="kitap_sil":
        with open("example.json","r",encoding="utf-8") as kitaplar:
            hepsi=json.load(kitaplar)

            kitapId=gelen["id"]
            bulundu=False

        for a in hepsi["kitaplar"]:
            if a["id"]==kitapId:
                a["kitap_adi"]=gelen["kitap_adi"]
                bulundu=True
                break

        with open("example.json","w",encoding="utf-8") as kitaplar:
            json.dump(hepsi,kitaplar,ensure_ascii=False,indent=4)  #ensure kısmı false olacak yoksa türkçe karakerler bozulur.

        if bulundu:
            cevap={
                "mesaj":"kitap bulundu"

            }
        else:
            cevap={
                "mesaj":"kitap yok cano"

            }

        socket.send_json(cevap)
        
   