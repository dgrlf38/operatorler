import random
sayi=random.randint(1,100)
#print(sayi)
i=0
while True:
    i+=1
    tahmin=int(input("sayıyı tahmin et"))

    if tahmin<sayi:
        print("sayıyı büyüt")
    elif tahmin>sayi:
        print("sayıyı küçült")
    else:
        print("tebrikler")
        print(i, "denemede doğru cevabı buldunuz.")
        break