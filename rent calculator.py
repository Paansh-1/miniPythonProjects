## inputs we need from the user
# total rent
# total food ordered for snacking
# electricity units spend
# charge per unit

## output
# total amount to pay

rent = int(input("Your rent "))
foodCost = int(input("Food order cost for snacks "))
unitsElectricity = int(input("Electricity units spend "))
chargeUnit = int(input("Charge per unit "))

totalRent = rent + foodCost + unitsElectricity*chargeUnit
print(totalRent)