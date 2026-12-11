"""
    Quadratic Equations: Exercises
"""

"""
    1. Quadratic Formula
    Exercise:
    Solve the equation x² - 5x + 6 = 0. Compute the discriminant and both roots, then print the results.
"""
# Your Solution...
x1=(5+((-5)**2-4*1*6)**(1/2))/(2*1)
x2=(5-((-5)**2-4*1*6)**(1/2))/(2*1)
print(int(x1),int(x2))
"""
    2. Nature of Roots
    Exercise:
    Determine the nature of roots for x² + 4x + 5 = 0. 
    Print a message indicating whether the roots are real and distinct, real and equal, or complex.
"""
# Your Solution...
d=4**2-4*1*5
if d<0:
    print("this roots are complex")
elif d==0:
    print("this roots are real and equal")
else:
    print("this roots are real and distinct")