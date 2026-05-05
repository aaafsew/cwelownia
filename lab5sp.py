import math
import matplotlib.pyplot as plt

x1 = [-1,0.5,1.5,2]
def f1(x):
    return math.exp(x)
def f1prim(x):
    return math.exp(x)

def f2(x):
    return 1/(1+x**2)
def f2prim(x):
    return -2*x/((1+x**2)**2)

def lagrange(x,f,x_list):
    n = len(x_list)
    p=0
    for j in range(n):
        l=1
        for i in range(n):
            if i != j:
                l *= (x-x_list[i])/(x_list[j]-x_list[i])
        p += l*f(x_list[j])
    return p
print(lagrange(1, f1, x1))

def hermit(x,f, fprime, x_list):
    p=0
    n = len(x_list)
    for j in range(n):
        l2 = 0
        l = 1
        for i in range(n):
            if i != j:
                l *= (x - x_list[i]) / (x_list[j] - x_list[i])
                l2 += 1/(x_list[j]-x_list[i])
        h = (1-2*(x-x_list[j])*l2)*l**2
        hdash = (x-x_list[j])*l**2
        p += (h*f(x_list[j]) + hdash*fprime(x_list[j]))
    return p
print(hermit(-1, f2,f2prim,x1))


