import time
import random
import secrets

omg1=random.randint(5, 100)
t1 = time.time()
t2 = int(t1+32645879)
t3 = int(t1*t2)
omg2=random.randint(5, 100)
t4 = int(t3*omg1)
t5 =t4+omg2
t6 = int (t5%100)
t7 = secrets.randbelow(100)
t8 = t6+t7
t9 = t8%100
print(t9)