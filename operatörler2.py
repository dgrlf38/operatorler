import random
from random import sample

operatorler=("+","-","/","*","//","**","%")


operator=random.sample(operatorler,3)

soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10)),operator[1],str(random.randint(1,10))

print(soru)
ayirici=""

soru=ayirici.join(soru)
print(soru)
"""""
import random
sorular=["52/3+5","8//3-2","2**5/3"]

sayi=random.randint(0,2)

print(sorular[sayi])
"""
sonuc=str(eval (soru))
print(sonuc)

cevap=input ("cevabı giriniz")
if cevap== sonuc:
    print("tebrikler")
else:
    print("yanlış cevap tekrar dene")"""""