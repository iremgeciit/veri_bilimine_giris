#100 bin elemanlı iki vektore nokta carpımı yapın.işlem zamanı ölçün
#aynı işlemi vektörizasyon ile yapın. işlem zamnanını ölçün.karşılaştırın.
#rektörizasyon önemli


from numpy import random 
from datetime import datetime

import numpy as np

x=random.randint(1000,size=(100000))
y=random.randint(1000, size=(100000))

z=0
start_time=datetime.now()
for idx in range(len(x)):
    z=z+x[idx]*y[idx]
    
end_time=datetime.now()
time_difference=(end_time- start_time).total_seconds()*10**3
print("execution time of program is:" ,time_difference, "ms")

start_time=datetime.now()
dot_product=np.dot(x,y)
end_time=datetime.now()
time_difference=(end_time-start_time).total_seconds()*10**3
print("execution time of program is:" ,time_difference, "ms")