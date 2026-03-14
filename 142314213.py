a = float(input())
b = float(input())
v = 0
m = 0
c = 0
d = 0
q = 0
xmax = 0
p = input("Выберите на мин или на макс?,1= макс 2 = мин")
while abs(b-a)>0.01*2:
    c = b-(b-a)*(((5**0.5)-1)/2)
    d = a-(b-a)*(((5**0.5)-1)/2)
    v = round((7.5*(c**2))-(c**3)+11,5)
    m = round((7.5*(d**2))-(d**3)+11,5)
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
    q+=1
xmax = (a+b)/2
print(round((7.5*(xmax**2))-(xmax**3)+11,1),q)
print(5454)