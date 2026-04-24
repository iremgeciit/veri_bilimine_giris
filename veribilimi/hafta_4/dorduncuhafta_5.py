#0 ile 100 arasında rastagele sayı

from numpy import random

# for i in range(100):
#     print(i+1,".sayi=",random.rand())

#-----------------------------------------------------

x=random.randint(100,size=(80))
print(type(x))
print("rastgele sayiniz:", x)

#--------------------------------------------------------

filter=x==0
new_array=x[filter]
print(new_array)