# Lets build an grade checker 
marks = float (input("What is your Marks:"))

if marks < 0 or marks > 100:
    print("INVALID MARKS YOU DUMB")
elif marks >=90:
    print("GRADE A")
elif marks >=75:
    print("GRADE B")
elif marks >=60:
    print("GRADE C")
elif marks >=40:
    print("GRADE D")
else:
    print ("YOU FAILEDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD")

print("EVALUATION COMPLETE")    


