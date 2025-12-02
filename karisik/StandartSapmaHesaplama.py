import math
dizi = [1,1,1,11,1,2,6,2,2,2,22,22,3,3,3,4,3,3,5,3]

ortalama = sum(dizi) / len(dizi)
ust = 0
for i in dizi:
    ust = ust + (ortalama-i)*(ortalama-i)

print("ss = " + str(math.sqrt(ust/(len(dizi)-0))))
