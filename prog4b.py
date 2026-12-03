
import scipy.stats as stats 
#for statistical functions
import scipy.linalg as linalg 
#for linear algebra functions
import scipy.integrate as integrate 
#for integration functions
import scipy.optimize as optimize 
#for optimization functions
import scipy.spatial as spatial
#for distance calucation

#prog1 to calclate distance between two points
#b=root(x2-x2)^2-(y2-y1)^2
a=(1,1)
b=(4,5)
print("Distance between points a and b:", spatial.distance.euclidean(a, b))

# fx=(x-3)^2  min value of function
def f(x):
    return (x - 3)**2

result = optimize.minimize_scalar(f)
print("Minimum value of function:", result.fun)
print("x at which minimum occurs:", result.x)