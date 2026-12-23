year = 0 
total = 0
interest_rate = 0
deposit = 50

for i in range(1 , 31):

    deposit += interest_rate

    interest_rate = deposit * (5.6 / 100)

    total = deposit + interest_rate 

    year += 1

    print(f"Year{year} | Deposit amount = ${deposit:.2f} | Interest rate = {interest_rate:.2f} | Total = ${total:.2f}")   