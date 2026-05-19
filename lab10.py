import math
import numpy as np
def f(x):
    return x * math.exp(x)

h0 = 0.4

def D(f,x,h):
    return (0.5/h)*(f(x+h)-f(x-h))

d = np.zeros((4,4))

def richardson(f,x,h):
    D0 = D(f,x,h)
    d[0][0] = D0
    for i in range(1,4):
        d[i][0] = D(f,x,h/(2**i))
    for i in range(1,4):
       for j in range(1,4):
           if i >= j:
                d[i][j] = ((4**(i))*d[i][j-1]-d[i-1][j-1])/(4**(i)-1)
           else:
               d[i][j] = 0
    return d

print(richardson(f,2,h0))