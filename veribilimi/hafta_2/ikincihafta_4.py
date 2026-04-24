#q girilinceye kadar klavyeden girilen sayıların ortalamasını alan kodu yaz.

sayi=input("enter a number")
toplam=0
count=0

while sayi!='q' :
    toplam += int(sayi)
    count+=1
    sayi=input("enter a number")

print(f"ortalama= {toplam/count}")    


    