import time
import random
import secrets
import matplotlib.pyplot as plt

x_list = []
y_list = []

# X从0平稳增加到200
for x in range(200):
    # 你原创的随机算法完整保留
    omg1=random.randint(5, 100)
    t1 = time.time()
    t2 = int(t1+32645879)
    t3 = int(t1*t2)
    omg2=random.randint(5, 100)
    t4 = int(t3*omg1)
    t5 = t4+omg2
    t6 = int (t5%100)
    t7 = secrets.randbelow(100)
    t8 = t6+t7
    t9 = t8%100
    
    x_list.append(x)
    y_list.append(t9)

# 绘制点+连线
plt.plot(x_list, y_list, marker='o', markersize=3, linewidth=1)
plt.grid(True, alpha=0.3)
plt.xlabel("X 平稳递增")
plt.ylabel("Y 自研混合随机数")
plt.title("X匀速增长，Y使用你写的随机算法生成折线")
plt.show()
