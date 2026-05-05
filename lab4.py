import math

def f(x):
    return math.cos(x) - x

def falsepos(xl,xr):
    tol = 1e-8
    error = tol+1
    iter = 0
    x0 = xl
    while error > tol:
        x1 = (xl*f(xr)-xr*f(xl))/(f(xr)-f(xl))
        iter += 1
        if x1 != 0:
            error = (abs(x0-x1))/(x1)
        if (f(xl) * f(x1) < 0):
            xr = x1
        else:
            xl = x1
        x0=x1
    return x1, iter
print(falsepos(0,1))

def secant(x0,x1):
    tol = 1e-8
    error = tol + 1
    iter = 0

    while error > tol:
        xnew = x1 - f(x1)*(x1-x0)/(f(x1)-f(x0))
        iter += 1
        if xnew != 0:
            error = (abs(x1 - xnew))/(xnew)
        x0 = x1
        x1 = xnew
    return x1, iter
result, iterations = secant(0,1)
print(f"Root: {result:.8f}, # of iterations: {iterations}")