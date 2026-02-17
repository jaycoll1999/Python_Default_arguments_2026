#WAP to print mutilipliction of 2 print 

def mul(*x):   #postional arbitary arguments--> tuple from output
    for i in x:
        mul=i*2
        print(mul)
mul(10,20,30,40,50)   #output print in the from tuple