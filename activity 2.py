a= int(input("What price did you buy the oranges at? "))
b= int(input("What price did you sell the oranges at? "))
c= b-a
if c>0:
    print ("You have a profit of", c)
else:
    print("You have a loss of", c)