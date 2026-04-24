#uygulama 2
#2 boyutlu düzlemde noktalar için bir sınıf tanımlayın. verilen 2 nokta arasındaki uzaklıgı bulan metot olsun.

class point:
    def __init__(self, x=0, y=0):
        self.x=x
        self.y=y
    
    def uzaklik(self,digerNokta):
        return  ((self.x-digerNokta.x)**2 + (self.y-digerNokta.y)**2)**0.5
    
    def __str__(self):
        return "<" + str(self.x) + ","+ str(self.y) + ">" #sadece stringler concate edilir !!!
    
p1=point(1,2)
p2=point(1,4)

print(f"ikisi arasındaki mesafe={p1.uzaklik(p2)}")
        

