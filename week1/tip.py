price = int(input("Enter the price of the item: "))
tip_percentage = int(input("Enter the tip percentage you would like to give: "))
tip_amount = price * (tip_percentage / 100)
print("The total price including tip is:", tip_amount )