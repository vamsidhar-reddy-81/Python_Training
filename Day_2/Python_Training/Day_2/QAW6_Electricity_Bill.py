#GIVEN NO OF UNTS CONSUMED BY A USER FIND THE ELECTRICITY BILL BASEDON NO OF UNITS CONSUMED BY THE USER
# FOR FIRST 50 UNITS THE CHARGE PER UNIT IS 2 RUPEES PER UNIT OVER USING WHICH FOR TEH NEXT 100 UNITS THE CHARGE PER UNITS IS 
# 3 RUPEES PER UNIT OVER USING WHICH FOR TEH NEXT 100 UNITS THE CHARGE PER UNITS IS 5 RUPEES
# ANY UNITS USED ABOVE THE LIMIT ARE CHARGED AT 10 RUPEES PER UNIT

amount = 0
units = int(input())
if units <= 0:
    print("Invalid")
else:
    if units <= 50:
        amount = units * 2
    elif units <= 150 :
        amount = 100 + ((units-50) * 3)
    elif units <= 250 :
        amount = 400 + (units-150) * 5
    else:
        amount = 900 + (units-250) * 10 
    print(amount)