# to find the person has profit or loss
amnt=int(input("Enter the amount: "))
selling_price=int(input("Enter the selling price: "))
sum=(selling_price-amnt)
print(sum)
if(selling_price>amnt):
    print(sum,"is a profit.")

else:
    print(sum,"is a loss.")