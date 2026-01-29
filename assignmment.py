ticket_count = 0
revenue_total = 0.0
journey_log = []


def show_menu():
    print("\n========================================")
    print("      CTA TICKETING SYSTEM")
    print("========================================")
    print("1. Sell a ticket")
    print("2. View ticket statistics")
    print("3. Exit system")
    print("========================================")


def input_zone(message):
    valid = False
    while not valid:
        try:
            zone = int(input(message))
            if zone > 0:
                valid = True
                return zone
            else:
                print("Zone number must be greater than zero.")
        except ValueError:
            print("Invalid input. Please enter numbers only.")


def fare_calculator(zone_a, zone_b):
    difference = abs(zone_a - zone_b)1
    base_price = 2.50
    extra_cost = difference * 1.25
    return base_price + extra_cost


def process_ticket_sale():
    global ticket_count, revenue_total

    print("\n=== Sell Ticket ===\n")

    from_zone = input_zone("Enter starting zone: ")
    to_zone = input_zone("Enter destination zone: ")

    ticket_price = fare_calculator(from_zone, to_zone)

    ticket_count += 1
    revenue_total += ticket_price
    journey_log.append((from_zone, to_zone))

    print("\nTicket sold successfully.")
    print(f"Fare charged: ${ticket_price:.2f}")

    input("\nPress Enter to return to the menu...")


def display_report():
    print("\n=== Ticket Statistics ===\n")

    if ticket_count == 0:
        print("Total tickets sold: 0")
        print("Total revenue: $0.00")
        print("Average fare: $0.00")
        print("Most common journey: N/A")
    else:
        avg_fare = revenue_total / ticket_count

        frequency = {}
        for record in journey_log:
            label = f"Zone {record[0]} to Zone {record[1]}"
            frequency[label] = frequency.get(label, 0) + 1

        popular_route = max(frequency, key=frequency.get)

        print(f"Total tickets sold: {ticket_count}")
        print(f"Total revenue: ${revenue_total:.2f}")
        print(f"Average fare: ${avg_fare:.2f}")
        print(f"Most common journey: {popular_route}")

    input("\nPress Enter to return to the menu...")


def run_system():
    running = True
    while running:
        show_menu()
        user_choice = input("Select an option: ")

        if user_choice == "1":
            process_ticket_sale()
        elif user_choice == "2":
            display_report()
        elif user_choice == "3":
            running = False
        else:
            print("Invalid option. Please select 1, 2 or 3.")


run_system()