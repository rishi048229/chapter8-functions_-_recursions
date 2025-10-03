
'''

factorial(5) = 5 x 4 x 3 x 2 x 1

'''
def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)

n = int(input("Enter the number: "))
print(f"The Factorial of this number is: {factorial(n)}")

# we used recursion here to solve the factorial of any number.