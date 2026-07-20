a = int (input(" enter your age: "))

if(a%2 == 0):
    print("a is even")

if(a>18):
    print("your are above the age of concent")
    print("good for you")

elif(a<0):
    print(" your are entering an invalid negative age")

elif(a==0):
    print(" you are entering 0 that is not valid age")

else:
    print("your are below the age of concent")

print("end of program")
