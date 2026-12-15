"""
    Quadratic Equations: Exercises
"""

"""
    1. Quadratic Formula
    Exercise:
    Solve the equation x² - 5x + 6 = 0. Compute the discriminant and both roots, then print the results.
"""
# Your Solution...
a,b,c = 1,-5,6

D=(b**2 - 4*a*c)

x1=(-b+D)/(2*a)
x2=(-b-D)/(2*a)

if(D>0):
    print(f"kök1={x1} ,kök2={x2}")
elif (D==0):
    print(f"kök={x1}")

else:
    print("Həqiq kök mövcud deyildir!")




"""
    2. Nature of Roots
    Exercise:
    Determine the nature of roots for x² + 4x + 5 = 0. 
    Print a message indicating whether the roots are real and distinct, real and equal, or complex.
"""
# Your Solution...
a,b,c = 1,4,5

D=(b**2 - 4*a*c)

if(D>0):
    print("the roots are real and distinct")

elif(D==0):
    print("real and equal")

else:
    print("complex")
