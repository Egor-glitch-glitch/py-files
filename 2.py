a = float(input())
b = float(input())
c = None
k = None
p = None
l = None
n = 7.5*a**2-a**3+11
while a<=b+0.01:
    print(round(n,2),round(a,2))
    if c is None or c<n:
        c = n
        k = round(a,2)
    if l is None or l>n:
        l = n
        p = round(a,2)
    a += 0.01
    n = 7.5*a**2-a**3+11
print(f"y1:{l},x1:{p},y2:{round(c,2)},x2:{k}")