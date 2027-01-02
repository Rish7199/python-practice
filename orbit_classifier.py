# Lets check altitude of the orbit 
alt = float(input("Enter the altitude of the orbit in kms:"))
if alt<0:
    print("INVALIDI ALTITIUDE")
elif alt <160:
    print("Too low - Burns into an atmosphere")
elif alt <=2000:
    print("Low Earth Orbit (LEO)")
elif alt <=35786:
    print("Medium / GEO Transfer Orbit")
else:
    print("High Earth Orbit (HEO)")

print("Orbit Check Complete")