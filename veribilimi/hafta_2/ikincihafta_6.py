#tekrarla4('ABCD') isimli bir fonksiyon yazınız. Bu fonksiyon giriş parametresi olarak girilen metin(string) 
#değişkenindeki her karakteri 4 kez tekrarlayarak yazsın.


# def tekrarla(str):


#     for x in str:
#         print (x*4)

# tekrarla("merhaba")

#hepsini yanyana yazacak şeklilde yap az once alt alta yazıyordu 

def tekrarla(str):

    toplam=""
    for x in str:
        toplam+=x*4
        
    print(toplam)

tekrarla("merhaba")



    
    