# Lets make an heartbeat checker 
try: 
    heart = int(input("Enter your heart rate :"))

    if heart < 60 :
        print("Low (Bradycardia) - Alert")
    elif heart <=100:
        print("Normal")
    elif heart > 100 :
        print("High (Tachycardia) - Alert")

except ValueError:
         print("error: enter a valid whole number")
