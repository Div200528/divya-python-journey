'''

factioral(1) = 1
factioral(2) = 2*1
factioral(3) = 3*2*1
factioral(4) = 4*3*2*1
factioral(5) = 5*4*3*2*1


factorial(n) = n*n-1 x.........3*2*1
factorial(n) = n* factorial(n-1) 


'''

def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)


n = int(input("Enter a number: "))
print(f"The factorial of this number is: {factorial(n)}")

