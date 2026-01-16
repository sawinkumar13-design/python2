def calculate_total(prices):
    total = 0
    for price in prices:
        total+=price
    return total

def apply_discount(total, discount_percent):
    total_dis = (total * discount_percent)/100
    final_price = total - total_dis
    return final_price
        
price = [100,34,56,78]
discount_percent = 10
value = calculate_total(price)
discounted_amount = apply_discount(value,discount_percent)
print(value)
print(discounted_amount)