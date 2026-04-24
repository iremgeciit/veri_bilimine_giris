import os 
print(os.getcwd())

# if os.path.isfile("dosyam.txt"):
#     with open("deneme.txt", "r") as file:
#        list=file.read()
#        print(list)

# else:
#     print("dosya yok")

#-------------------------------------------------------




#TRY-EXCEPT İLE YAZ.

# dosya_adi = "dosyam.txt"

# try:
#     if os.path.isfile(dosya_adi):
#         print(f"'{dosya_adi}' dosyasi bulundu. ")
#         with open(dosya_adi, "r") as file:
#             icerik = file.read()
#             print("\n--- DOSYA İÇERİĞİ ---\n")
#             print(icerik)
    
#     else:
#         print(f"Hata: '{dosya_adi}' adında bir dosya mevcut değil.")

# except Exception as e:
#     print(f"Beklenmedik bir hata oluştu: {e}")



#------------------------------------------------------------
# bosluk doldurmada cıkar bakkk


import os
print(os.getcwd())

try:
    with open("dosyam.txt","r") as file:
        list=file.readlines()
        print(list)
except Exception as error:
    print(error)

# for satir in list:
#     print(satir)

for idx,satir in enumerate(list):
    print(idx+1, " ",satir)

    #dsoya silme

os.remove("dosyam.txt")
os.rmdir("dosyam.txt")