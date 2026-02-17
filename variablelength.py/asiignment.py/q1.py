
def simpleInterst(principle,time,rate=5):
    totalInterst=principle*rate*time/100
    print(totalInterst)

principle=int(input("enter the principle amount:"))
time=int(input("enter a the period of time:"))

simpleInterst(principle,time)