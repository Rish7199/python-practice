# Lets build an launch desciison checker
wind = float(input("Enter the wind speed in Km/h:"))
visibility = float(input("What is the visibility in Km:"))
temp = float(input("What is the temperature in celcius:"))

status = "GO FOR LAUNCH"

if wind>50:
    status = "SRUB = High wind speed"
if visibility < 5:
    status = "SCRUB= Low visibility"
if temp <-10 or temp > 40:
    status = "SCRUB = Temperature is out of range"

print(status)