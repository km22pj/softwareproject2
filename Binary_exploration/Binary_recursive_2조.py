import random
import time

def recbinsearch(List, l, u, target):
    while l <= u:
        m = (l+u)//2
        if List[m] == target:
            return m
        elif List[m] < target:
            return recbinsearch(List, m+1, u, target)
        elif List[m] > target:
            return recbinsearch(List, l, m-1, target)
    return -1

numofnbrs = int(input("Enter a number: "))
numbers = []
for i in range(numofnbrs):
    numbers += [random.randint(0, 100)]

numbers = sorted(numbers)
print(numbers)

target = int(input("Enter the number of targets: "))
ts = time.time()
idx = recbinsearch(numbers, 0, len(numbers)-1, target)
ts = time.time() - ts
if idx == -1:
    print("recbinsearch %d: not found %d time %.6f" % (target, idx, ts))
else:
    print("recbinsearch %d: found %d time %.6f" % (target, idx, ts))