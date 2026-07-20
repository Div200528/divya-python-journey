marks1 = int(input("Enter Marks1: "))
marks2 = int(input("Enter Marks2: "))
marks3 = int(input("Enter Marks3: "))

#check for total percentage
total_percentage =(100*(marks1 + marks2 +marks3))/300

if(total_percentage>=40):
    print("you are pass")
else:
    print("you failed, try again next year:", total_percentage)