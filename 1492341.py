a = float(input())
b = float(input())
c = None
k = None
p = None
l = None
n = a**3+12*a**2+36*a+5
while a<=b+0.01:
    print(round(n,2),round(a,2))
    if c is None or c<n:
        c = n
        k = round(a,2)
    if l is None or l>n:
        l = n
        p = round(a,2)
    a += 0.01
    n = a**3+12*a**2+36*a+5
print(f"y1:{l},x1:{p},ydasas2:{round(c,2)},x2:{k}")