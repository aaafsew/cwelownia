import math
import matplotlib.pyplot as plt
def f(x):
    return x*math.exp(x)
def fprim(x):
    return (x+1)*math.exp(x)
def fbis(x):
    return (x+2)*math.exp(x)

def forward_approx(x,h):
    return (f(x+h)-f(x))/h
def center_approx(x,h):
    return (f(x+h)-f(x-h))/(2*h)
def forward_approx_bis(x,h):
    return (f(x)-2*f(x+h)+f(x+2*h))/(h**2)
def center_approx_bis(x,h):
    return (f(x+h)+f(x-h)-2*f(x))/(h**2)

hlist = [x/100 for x in range(5,51,5)]
n = len(hlist)

fprim1 = [0]*n
fprim2 = [0]*n
fbis1 = [0]*n
fbis2 = [0]*n
errorprim_center = [0]*n
errorprim_forward = [0]*n
errorbis_center = [0]*n
errorbis_forward = [0]*n

fprim_exact = fprim(2)
fbis_exact = fbis(2)

for i in range(n):
    fprim1[i] = forward_approx(2,hlist[i])
    fprim2[i] = center_approx(2, hlist[i])
    fbis1[i] = forward_approx_bis(2, hlist[i])
    fbis2[i] = forward_approx_bis(2, hlist[i])
    errorprim_forward[i] = abs(fprim1[i] - fprim_exact)
    errorprim_center[i] = abs(fprim2[i] - fprim_exact)        #son

lnh = [math.log(x) for x in hlist]
lnerr1 = [math.log(x) for x in errorprim_forward]
lnerr2 = [math.log(x) for x in errorprim_center]

def slope(x,y,n):
    sumx, sumy, sumxy, sumx2 = 0,0,0,0
    for i in range(n):
        sumx += x[i];
        sumy += y[i];
        sumxy += x[i]*y[i]
        sumx2 += x[i]*x[i]
    a = (n*sumxy-sumx*sumy)/(n*sumx2 - sumx**2)
    return a

a1 = slope(lnh, lnerr1, n)
a2 = slope(lnh, lnerr2, n)
print(a1)
print(a2)

plt.plot(lnh,lnerr1,marker = 'o')
plt.plot(lnh, lnerr2,marker = 'v')
plt.show()


