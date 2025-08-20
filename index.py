"""
1. A function named calculate_discount(price, discount_percent) that calculates the final price
after applying a discount. The function should take the original price (price) and the discount
percentage (discount_percent) as parameters. If the discount is 20% or higher, apply 
the discount; otherwise, return the original price.
"""

def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price
    
#A trial to see if my code works.
print(calculate_discount(1000, 19))
print(calculate_discount(1000, 24))


"""
Using the calculate_discount function, prompt the user to enter the original price of an item and 
the discount percentage. Print the final price after applying the discount, or if no discount was
 applied, print the original price.
"""
original_price=float(input("please key in the original price of the item:"))
discount_percent=float(input("Please key in the price discount displayed in the item:"))
discount_amount = original_price * discount_percent/100
final_price=original_price - discount_amount
if discount_percent >= 20:
    print(f"Discount Applied! The final price will be: ${final_price}")
else:
    print(f"No discount allowed! The price remains: ${original_price}")

