shop_name = input("What is the shop name? ").strip()
price = float(input("What is the price? "))
days_late = int(input("How many days late is the payment? "))

tax = price * 0.23
total = price + tax
weeks = days_late // 7
days = days_late % 7


print(f"Shop:   {shop_name}")
print(f"Price:  €{price:.2f}")
print(f"Tax:    €{tax:.2f}")
print(f"Total:  €{total:.2f}")
print(f"{weeks} weeks and {days} days late")
