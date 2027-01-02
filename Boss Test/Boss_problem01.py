# Lets make an deep space probe telemetry checker 
try:

  probe_name = str(input("Enter your name:"))
  distanceearth = float(input("Enter the distance from earth in kms:"))
  fuellevel = float(input("Enter the fuel level in percentage:"))
  panels = int(input("Enter the number of panels deployed:"))

    # Validate the Equation
  if distanceearth <= 0 or fuellevel < 0 or fuellevel > 100 or panels < 0:
    print("INVALID INPUTS")
  else:
    # Math Check
    sol = 299792.458 #speed of light in kms/s
    roundtrip_mili = round((distanceearth*2/sol)*1000 , 2) #round trip time in miliseconds
    total_cells = panels*6
    full_tanks = fuellevel // 10
    leftover_fuel= fuellevel % 10 

    # Signal Status Check 
    if roundtrip_mili > 10000:
     signal = "CRITICAL DELAY"
    elif roundtrip_mili > 2000:
     signal = "HIGH DELAY"
    else:
     signal = "SIGNAL NOMINAL"
    # Power Status 
    if panels ==0:
        power= ("NO POWEER")
    elif panels < 4 and fuellevel < 50:
        power = ("LOW POWER BACKUP")
    elif panels >= 4 and fuellevel >= 50:
        power = ("POWER OPTIMAL")
    else:
        power = ("STANDBY MODE")
    
    print("=" * 30)
    print(probe_name + " REPORT")
    print("Round-trip time (ms):", round(roundtrip_mili, 2))
    print("Total cells:", total_cells)
    print("Full tanks:", int(fuellevel) // 10, "| Leftover fuel:", int(fuellevel) % 10)
    print("Signal:", signal)
    print("Power:", power)
    print("=" * 30)

except ValueError:
    print("ERROR: Invalid numeric input")

print("TELEMETRY AUDIT COMPLETE")