#örnek bir sınıf 
class student:
     """A class representing a student"""
     def __init__ (self,n,a):
        self.full_name=n
        self.age=a

     def get_age(self):
       return self.age
     
ogrenci1=student("ahmet yılmaz", 20)  #instance
print(f"ogrenci adı ={ogrenci1.full_name}, yaşı={ogrenci1.get_age()}") #parantez içinde kullanılır metot kullanırsan get age gibi
# argüman içeriyorsa onu da belli etmen gerekir.