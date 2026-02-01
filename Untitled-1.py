import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as mpl
from pandas import Series, DataFrame

"""
length = int(input("Введите число шагов: "))
path = []
i = 0
for _ in range(length):
    if random.randint(0, 1) == 1:
        i += 1
    else:
        i -= 1
    path.append(i)

mpl.plot(path)
mpl.show()

randomList = np.random.rand(20)
mySeria = pd.Series(randomList)
print(mySeria)
print(mySeria[mySeria > 0.5])
print(mySeria.mean())

arr = ["d","b","c","b","c","a"]
k = 2
res = []
n = len(arr)
i = 0
while i < n:
    if arr[i] not in arr[i+1:] and arr[i] not in res:
        res.append(arr[i])
    arr = arr[i:]
    n = len(arr)
    i +=1
    
print(arr, res)
if len(res) <= k:
    print("")
else:
    print(res[k-1])"""

nums = [4, 3, 1, 6]
for i in range(len(nums)-1):
    if (nums[i] % 2) == (nums[i+1] & 2):
        print(False, i, (nums[i] % 2), (nums[i+1] & 2))
    print(True, i, (nums[i] % 2), "|", i+1, (nums[i+1] % 2))
print(True, i)