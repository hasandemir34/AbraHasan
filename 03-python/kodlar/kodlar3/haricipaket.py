from termcolor import cprint  #direkt yazdırmak içinmiş deneyleim
from termcolor import colored
#Terminale renkli çıktı verebilmek için termcolor kütüphanesinden 
# colored fonksiyonunu projeye dahil eder.

sonuc=colored("merhaba",color="blue",on_color="on_green")#yazı mavi arka yeşil

print(sonuc)

cprint("deneme",color="red",on_color="on_yellow")