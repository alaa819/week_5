#to calculate the total bill
def calculate_total(coffee, tea, sandwich):
    total = coffee * 8.5 + tea * 6 + sandwich * 12
    return total

#to print the receipt
def print_receipt(customer, coffee, tea, sandwich, total):
    print("Customer:", customer)
    print("Coffee:", coffee)
    print("Tea:", tea)
    print("Sandwich:", sandwich)
    print("Total: RM", total)