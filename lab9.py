import math
import sympy as sp

x = sp.symbols('x')

def f(x):
    return sp.sin(x)

def fprime(f,x):
    return sp.diff(f,x)
def f3(f,x):
    return sp.diff(f,x,3)


f1 = fprime(f,x)
f3 = f3(f,x)

lowbound = 0
upbound = math.pi

def trapezoid(f,n,low,up):
    h = (up-low)/n
    integral = (h/2)*(f(low)+f(up))
    for i in range(1,n):
        integral += h*f(low+i*h)
    return integral

def homer_simpson(f,n,low,up):
    integral = 0
    h = (up-low)/n
    for i in range(n):
        if i == 0 or i == n:
            integral += f(low + i*h)
        elif i%2 == 0:
            integral += 2*f(low + i*h)
        else:
            integral += 4*f(low + i*h)
    integral *= h/3
    return integral

def boole(f,n,low,up):
    integral = 0
    h = (up - low) / n
    for i in range(n):
        if i == 0 or i == n:
            integral += 7*f(low + i * h)
        elif i==1 or i==n-1 or i==3 or i==n-3:
            integral +=  32 * f(low + i * h)
        elif i == 2 or i == n-2:
            integral += 12 * f(low + i * h)
        else:
            integral += 14 * f(low + i * h)
    integral *= 2*h / 45
    return integral

def oiler(f,n,low,up):
    h = (up-low)/n
    base = trapezoid(f,n,low,up)
    integral = base + (h**2/12)*(f1(low) - f1(up)) - (h**4/720)*(f3(low) - l3(up))
    return integral


print(homer_simpson(f,8,lowbound,upbound)) # dziala


print(trapezoid(f,8,lowbound,upbound)) # dziala

print(boole(f,8,lowbound,upbound))

print(oiler(f,8,lowbound,upbound))