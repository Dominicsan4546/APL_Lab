Deposit = 0
Month = 0
Total = 0 
for i in range (1 , 13):

    interest_rate = Deposit * ((3/100)/12)

    Deposit += 50

    Month += 1

    Total = Deposit + interest_rate

print(f"Month{Month} | Deposit = ${Deposit} | interest rate = {interest_rate} | Total = ${Total}")

