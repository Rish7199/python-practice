# Lets print an card 

star_name = str (input("Name:"))
distance = float(input("Distance:"))
magnitude = float(input("Magnitude:"))
Numberofplanets = int(input("No. of planets:"))

card = (
"\n=====Star Catalog=====\n"
+"Name:" + star_name + "\n"
+"Distance:" + str(distance) + "light years\n"
+"Magnitude:" + str(magnitude) + "\n"
+"Planets:" + str(Numberofplanets) + "\n"
+"===========================" + "\n" 
)
print(card)