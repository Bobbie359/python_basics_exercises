record_seconds = float(input())
distance_meters = float(input())
time_per_meter = float(input())


time_without_resistance = distance_meters * time_per_meter


times_slowed_down = distance_meters // 15
delay_from_resistance = times_slowed_down * 12.5

total_time = time_without_resistance + delay_from_resistance

if total_time < record_seconds:
    print(f"Yes, he succeeded! The new world record is {total_time:.2f} seconds.")
else:
    seconds_slower = total_time - record_seconds
    print(f"No, he failed! He was {seconds_slower:.2f} seconds slower.")