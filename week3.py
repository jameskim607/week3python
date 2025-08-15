def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price-discount_amount
    else:
        return price
price = float(input("enter the original price:"))
discount_percent = float(input("enter the discount_percentage:"))
final_price=calculate_discount(price, discount_percent)
print("final price: ", final_price)