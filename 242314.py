a = float(input())
b = float(input())
v = 0
m = 0
c = 0
d = 0
xmax = 0
p = input("Выберите на мин или на макс?,1= макс 2 = мин")
while abs(b-a)>0.01*2:
    c = b-(b-a)*(((5**0.5)-1)/2)
    d = a-(b-a)*(((5**0.5)-1)/2)
    v = round(c**3+12*c**2+36*c+5,5)
    m = round(d**3+12*d**2+36*d+5,5)
    if p == "1":
        if v>m:
            a=c
        elif m>v:
            b=d
        else:
            a = c
            b = d
    else:
        if v>m:
            b=d
        elif m>v:
            a=c
        else:
            a = c
            b = d
    print(a,b)
xmax = (a+b)/2
print(round(xmax**3+12*xmax**2+36*xmax+5,0))