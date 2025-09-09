def main():
    # Read inputs
    racket_price = float(input())
    racket_count = int(input())
    shoes_count = int(input())
    
    # Calculate shoe price
    shoe_price = racket_price / 6
    
    # Calculate totals
    rackets_total = racket_price * racket_count
    shoes_total = shoe_price * shoes_count
    other_equipment = 0.2 * (rackets_total + shoes_total)
    total_cost = rackets_total + shoes_total + other_equipment
    
    # Calculate payments
    djokovic_payment = total_cost // 8  # Integer division for rounding down
    sponsors_payment = int(-(-total_cost * 7 // 8))  # Ceiling division for rounding up
    
    # Print results
    print(f"Price to be paid by Djokovic {djokovic_payment}")
    print(f"Price to be paid by sponsors {sponsors_payment}")

if __name__ == "__main__":
    main()
