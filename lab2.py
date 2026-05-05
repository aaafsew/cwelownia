import numpy as np
import sympy as sp


x,y = sp.symbols('x y')

def function(y):
    return sp.cos(y)-y


x0=0
iteration = 0
tolerance = 1e-8
error = 1

while True:
    x = x0-(function(x).subs(x,x0))/(sp.diff(function(x),x).subs(x,x0))
    iteration += 1
    if abs((x-x0)/x) <= tolerance:
        break
    x0=x
print(x)
print(iteration)



