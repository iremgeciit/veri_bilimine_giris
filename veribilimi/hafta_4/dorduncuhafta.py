import os 

print(os.getcwd())

file=open("dosyam.txt","w")
#file=open(r"C:Users\")//basına r koy ya da  her birine \\ koy ama r daha rahat
file.write("merhaba dunya")
file.close()



#otomotik kapatma
#with open("deneme.txt", "w") as file:
with open("C:\\Users\\iremq\\OneDrive\\Masaüstü\\veribilimi\\hafta_4","w") as file:
    file.write("merhaba dunya")
    file.write("\n hello world")
    file.writelines(["merhaba dünya", "hello world" "\n5"]) #içinin hep string olması gerekir.



#dosya okuma
with open("dosyam.txt","r") as file:
    list=file.read()

print(list)




