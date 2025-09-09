n_jury = int(input())
total_grades_sum = 0
total_presentations_count = 0

while True:
    presentation = input()
    if presentation == 'Finish':
        break

    current_presentation_grades_sum = 0  # Нулираме сумата за всяка нова презентация
    for _ in range(n_jury):
        grade = float(input())
        current_presentation_grades_sum += grade

    average_presentation_grade = current_presentation_grades_sum / n_jury
    total_grades_sum += average_presentation_grade
    total_presentations_count += 1

    print(f"{presentation} - {average_presentation_grade:.2f}.")

if total_presentations_count > 0:
    final_assessment = total_grades_sum / total_presentations_count
    print(f"Student's final assessment is {final_assessment:.2f}.")
else:
    print("No presentations were evaluated.")