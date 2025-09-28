import time

def fibo(n):
    list_ = [0, 1]
    if n < 0:
        return n
    elif 0 <= n < 2:
        return list_[n]
    else:
        for i in range(1, n):
            list_.append(list_[-1]+list_[-2])
        return list_[-1]


while True:
    nbr = int(input("Enter a number: "))
    if nbr <= -1:
        break
    ts = time.time()
    fibonumber = fibo(nbr)
    ts = time.time() - ts
    print("Fibo(%d)=%d, time %.6f" %(nbr, fibonumber, ts))
