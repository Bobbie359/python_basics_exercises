total_tickets = 0
student_tickets = 0
standard_tickets = 0
kid_tickets = 0

while True:
    try:
        movie_name = input()
    except EOFError:
        break

    if movie_name == "Finish":
        break

    try:
        free_seats = int(input())
    except (EOFError, ValueError):
        break

    sold_seats = 0

    while sold_seats < free_seats:
        try:
            ticket_type = input()
        except EOFError:
            break

        if ticket_type == "End":
            break

        if ticket_type == "student":
            student_tickets += 1
        elif ticket_type == "standard":
            standard_tickets += 1
        elif ticket_type == "kid":
            kid_tickets += 1

        sold_seats += 1
        total_tickets += 1

    if free_seats > 0:
        percentage_full = (sold_seats / free_seats) * 100
        print(f"{movie_name} - {percentage_full:.2f}% full.")

if total_tickets > 0:
    print(f"Total tickets: {total_tickets}")
    print(f"{(student_tickets / total_tickets) * 100:.2f}% student tickets.")
    print(f"{(standard_tickets / total_tickets) * 100:.2f}% standard tickets.")
    print(f"{(kid_tickets / total_tickets) * 100:.2f}% kids tickets.")
else:
    print("No tickets sold.")