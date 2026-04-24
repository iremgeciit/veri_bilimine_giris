try:
    sayi1=input("ilk sayiyi giriniz:")
    sayi2=input("iikinci sayiyi giriniz:")
    sonuc=int(sayi1)/int(sayi2)
    print(sonuc)

except ValueError:
    print("yanlış değer!")

except ZeroDivisionError:
    print("0'a bölme yapamazsınız!")

finally:
    print("işlem gerçekleştirildi!")

    #spesifik hata trürleri(ValueError, ZeroDivisionError gibi) yerine Exception olarak yazasarsan da olur