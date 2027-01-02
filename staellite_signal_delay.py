# Lets print sateelite distance and time 
distance = float (input("What is the distance:"))
speedoflight = 299792.458
traveltime = (distance / speedoflight )
print ("Onw way time in Sec:" , round(traveltime , 4))
print ("One way time in milisec" , round (traveltime*1000 , 2))