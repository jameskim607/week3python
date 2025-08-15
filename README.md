# Discount Calculator

This is a simple Python program that calculates the final price of an item after applying a discount.  
If the discount percentage is **20% or higher**, the discount is applied. Otherwise, the original price is returned.

## Features
- Calculates the final price after applying a discount
- Applies the discount only if it is **20% or higher**
- Takes user input for the price and discount percentage

## How It Works
1. The user enters the original price of the item.
2. The user enters the discount percentage.
3. If the discount is **20% or more**, the program applies it and returns the reduced price.
4. If the discount is less than 20%, the program returns the original price.

## Code Example
```python
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price

price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))
final_price = calculate_discount(price, discount_percent)
print("Final price:", final_price)
