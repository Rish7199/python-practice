# lets calculate the tip and total bill
bill = input ("How much is your bill:")
bill = float(bill)
tippercent = input ("How much you wanna tip:")
tippercent = float(tippercent)

tip = bill * (tippercent/100)

total = bill + tip

print (tip)
print(total)