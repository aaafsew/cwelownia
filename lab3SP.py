

def function(x):
    return (6435*(x**8)-12012*(x**6)+6390*(x**4)-1260*(x**2)+35)/128
def deriv(x):
    return(51840*x**7-72072*x**5+27720*x**3-2520*x)/128




def hybrid(xl,xr,f,df):
    x0=xl
    rhapson_iter = 0
    bisec_iter = 0
    err=1
    tolerance = 1e-8

    while err > tolerance:
        if ((x0-xl)*df(x0) - f(x0)) * ((x0-xr)*df(x0) - f(x0)) <= 0:
            x1 = x0 - (f(x0)/df(x0))
            rhapson_iter+=1
        else:
            x1 = (xl+xr)/2
            bisec_iter+=1

        if f(x1) * f(xl) < 0:
            xr = x1
        else:
            xl = x1

        if x1 != 0:
            err = abs((x1-x0)/x1)
        else:
            err=0
        x0=x1

    return x1, rhapson_iter,bisec_iter

root, rhit, bisit = hybrid(0.4,0.7,function,deriv)
print(root)
print(rhit)
print(bisit)



