budget = float(input())
num_video_cards = int(input())
num_processors = int(input())
num_ram_memory = int(input())

PRICE_VIDEO_CARD = 250.0
total_price_video_cards = num_video_cards * PRICE_VIDEO_CARD

price_per_processor = total_price_video_cards * 0.35
total_price_processors = num_processors * price_per_processor

price_per_ram_memory = total_price_video_cards * 0.10
total_price_ram_memory = num_ram_memory * price_per_ram_memory

total_sum = total_price_video_cards + total_price_processors + total_price_ram_memory

if num_video_cards > num_processors:
    discount = total_sum * 0.15
    total_sum -= discount

if budget >= total_sum:
    remaining_budget = budget - total_sum
    print(f"You have {remaining_budget:.2f} leva left!")
else:
    needed_money = total_sum - budget
    print(f"Not enough money! You need {needed_money:.2f} leva more!")