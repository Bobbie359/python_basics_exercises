budget = float(input())
statists = int(input())
clothes_price = float(input())
decoder = budget * 0.10

total_clothes_price = clothes_price * statists

if statists > 150:
    total_clothes_price *= 0.90

total_costs = decoder + total_clothes_price

difference = abs(total_costs - budget)

if total_costs > budget:
    print(f"Not enough money!")
    print(f"Wingard needs {difference:.2f} leva more.")
else:
    print(f"Action!")
    print (f"Wingard starts filming with {difference:.2f} leva left.")

