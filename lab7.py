import math

points = [-5,-4,-3,-2,-1,0,1,2,3,4,5]
n = len(points)
h = 1
def gauss_elimination(a, b, c, r, length):
    x = [0] * length # just to iterate it
    beta = [0] * length
    rho = [0] * length
    beta[0] = b[0]
    rho[0] = r[0]

    for j in range(1, len(r)):
        beta[j] = b[j] - a[j-1] * c[j-1] / beta[j-1]    # we use a[j-1] instead of a[j] (as in instruction) to prevent out-of-range error
        rho[j] = r[j] - a[j-1] * rho[j-1] / beta[j-1]   # its because there are 4 values of a, but indexing (in instruction) start from 2

    n = len(r)-1
    x[n] = rho[n]/beta[n]

    for j in range(len(r)-2, -1, -1):
        x[j] = (rho[j] - c[j] * x[j+1])/(beta[j])

    return x

def f(x):
    return 1/(1+x**2)



def calculate_bot_diagonal(step, size):
    bottom_diagonal = [step] * (size - 3)
    bottom_diagonal.insert(0, 0)
    bottom_diagonal.append(0)
    return bottom_diagonal

def calculate_mid_diagonal(step,size):
    mid_diag = [4*step] * (size-2)
    mid_diag.insert(0,1)
    mid_diag.append(1)
    return mid_diag

def calculate_top_diagonal(step, size):
    top_diagonal = [step] * (size - 3)
    top_diagonal.insert(0, 0)
    top_diagonal.append(0)
    return top_diagonal





diag_a = calculate_bot_diagonal(h,n)
diag_b = calculate_mid_diagonal(h,n)
diag_c = calculate_top_diagonal(h,n)

p = n*[0]
for i in range(n):
    p[i] = f(points[i])

r = n*[0]
for i in range(1,n-1):
    r[i] = (6/h)*(p[i+1]+p[i-1]-2*p[i])

pbis = gauss_elimination(diag_a,diag_b,diag_c,r,n)

print(pbis)

x = [i/10 for i in range(-50,50,1)]

def cubic(pts,q,qbis,h,x,n):
    polyn = 100*[0]
    for i in range(n):
        for j in range(len(x)):
            if pts[i] <= x[j] < pts[i+1]:
                polyn[j] = q[i] + ((q[i+1]-q[i])/h - (h*qbis[i+1])/6 - (h*qbis[i])/3)*(x[j]-pts[i]) + (qbis[i]/2) * (x[j]-pts[i])**2 + (qbis[i+1]-qbis[i])/(6*h)*(x[j]-pts[i])**3
    return polyn
polynomial = cubic(points,p,pbis,h,x,n)
print(polynomial)