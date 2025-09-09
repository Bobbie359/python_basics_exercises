excursion_price = float(input())
puzzles = int(input())
dolls = int(input())
bears = int(input())
minions = int(input())
trucks = int(input())

puzzle_price = 2.60
doll_price = 3.00
bear_price = 4.10
minion_price = 8.20
truck_price = 2.00

total_price = ((puzzle_price * puzzles)
               + (doll_price * dolls) + (bear_price * bears)
               + (minion_price * minions) + (truck_price * trucks))

total_toys = puzzles + dolls + bears + minions + trucks

if total_toys >= 50:
    total_price *= 0.75

rent = total_price * 0.10
profit = total_price - rent

difference = abs(profit - excursion_price)

if profit >= excursion_price:
    print(f"Yes! {difference:.2f} lv left.")
else:
    print(f"Not enough money! {difference:.2f} lv needed.")
