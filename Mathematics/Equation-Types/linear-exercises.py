"""
    1. Simple Equation: ax + b = 0

    Exercise:
    Solve the equation 4x - 8 = 12. Write code to compute x and print the result.
"""
# Your Solution...
#4x - 8 = 12  ==> 4x = 12+8  ==> x= (12+8)/4 ==> x = 5

a=4
b=8
c=12

x=(c+b)/a
print(f"x = {x}")



"""
    2. Symbolic Solution with Sympy
       Use sympy to solve equations symbolically—handy when you don’t want to rearrange by hand.
    
    Exercise:
    Symbolically solve the equation 7x + 5 = 3x + 13. Use sympy and print the solution.
"""
# Your Solution...
from  sympy import Eq ,solve ,symbols
x=symbols("x")

Beraberlik = Eq(7*x+5,3*x+13)

Netice = solve (Beraberlik,x)

print(f"Netice = {Netice}")

"""
    3. Solving a System of Linear Equations with NumPy
       For multiple variables, write in matrix form Ax=b and use numpy.linalg.solve.
    
    Exercise:
       Solve the system:
           3x + 2y = 11
           2x -  y =  1
       Use numpy.linalg.solve and print x and y.
"""
# Your Solution...
import numpy as np

Emsal = np.array ([
    [3,2],
    [2,-1]
])
cvb = np.array ([11,1])

x,y = np.linalg.solve(Emsal ,cvb)

print(f"x = {x} , y = {y}")



