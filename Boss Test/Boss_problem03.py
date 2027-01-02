# Ground Station Packet and Signal Auditor 
try:
    name = str(input("Enter Your Name:"))
    bits = int(input("Enter the number of bits received:"))
    biterror = float(input("Enter the bit error rate from 0 to 1:"))
    elevation = float(input("Enter the elevation of the satellite in degrees:"))
    temp = float(input("Enter the temperature in celcius:"))
    if bits < 0 or biterror < 0 or biterror > 1 or elevation < 0 or elevation > 90 or temp < -40 or temp > 85:
        print(" CRITICAL- INVALID TELEMETRY DATA")
    else:
        # MATTHS 
     packet = 1024
     full_packets = bits // packet
     leftover_bits = bits % packet 
     error_bits = int(bits*biterror)
     score = (elevation*10) - (temp*0.5) - (biterror*1000)
        #  LINK STATUS CHECK
    if elevation < 10 or temp < -20 or temp >70 :
       link = "LINK CRITICAL"
    elif biterror > 0.1 or error_bits > full_packets:
       link = "LINK DEGRADED"
    elif leftover_bits == 0  and full_packets >= 10 and score > 100:
       link = "PERFECT FRAME SYNC"
    else :
       link = "LINK NOMINAL"
       # PARITY CHECK
    if bits % 2 == 0 :
       parity=("EVEN PARITY")
    else:
       parity=("ODD PARITY")

    print("="*30)
    print("NAME:" , name*2 + "\n" + " REPORT")
    print("FULL PACKETS:" , full_packets)
    print("LEFTOVER BITS:" , leftover_bits)
    print("ERROR BITS:" , error_bits)
    print("SCORE:" , round(score , 2))
    print("LINK STATUS:" , link)
    print("PARITY CHECK:" , parity)
    print("="*30)
except ValueError:
   print("ERROR: Invalid Numeric type")
print("AUDIT TERMINATED")