# Lets build an time splitter 
total = int(input("How much Seconds:"))
hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60

print (hours)
print (minutes)
print (seconds)