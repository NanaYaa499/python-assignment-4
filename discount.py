#function to calculate discount
def calculate_discount(price, discount_percent):
    if discount_percent >=20:
        discounted_price = price * (discount_percent/100)
        amount_payable = price - discounted_price
        return amount_payable
    else:
        return price
    
#main code
price = float(input("Enter the price of the item: "))
discount_percent = float(input("Enter the discount you want to be applied: "))
amount_payable = calculate_discount(price, discount_percent)
if discount_percent >= 20:
    print(f"Discount applied! Pay an amount of {amount_payable} to the cashier")
else:
    print(f"Oops! No discount applied. Pay an amount of {price} to the cashier")
