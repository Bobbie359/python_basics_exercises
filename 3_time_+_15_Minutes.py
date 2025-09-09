hours = int(input())
minutes = int(input())

total_minutes = minutes + 15

new_hours = hours + (total_minutes // 60)
new_minutes = total_minutes % 60

if new_hours >= 24:
    new_hours = new_hours % 24

print(f"{new_hours}:{new_minutes:02d}")