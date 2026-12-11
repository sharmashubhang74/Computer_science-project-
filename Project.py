import csv
import os

FILENAME = "medicines.csv"

# Automatically creates the CSV file with headers if it doesn't exist yet
def initialize_file():
    if not os.path.exists(FILENAME):
        with open(FILENAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Med_ID", "Name", "Price", "Stock"])
            # Adding 2 sample medicines so you can test it right away
            writer.writerow(["101", "Paracetamol", "25.0", "50"])
            writer.writerow(["102", "Vitamin C", "40.0", "30"])

# 1. Add a new medicine to the file
def add_medicine():
    med_id = input("Enter Medicine ID: ")
    name = input("Enter Medicine Name: ")
    price = float(input("Enter Price per strip: "))
    stock = int(input("Enter Stock Quantity: "))

    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([med_id, name, price, stock])
    print("-> Medicine added successfully!\n")

# 2. View all saved medicines
def view_medicines():
    print("\n--- AVAILABLE MEDICINES ---")
    with open(FILENAME, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(f"{row[0]:<10} {row[1]:<20} {row[2]:<10} {row[3]:<10}")
    print("-" * 50 + "\n")

# 3. Search for a specific medicine
def search_medicine():
    search_name = input("Enter Medicine Name to search: ").lower()
    found = False
    with open(FILENAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        for row in reader:
            if search_name in row[1].lower():
                print(f"Found -> ID: {row[0]} | Name: {row[1]} | Price: Rs.{row[2]} | Stock: {row[3]}")
                found = True
    if not found:
        print("-> Medicine not found.\n")
    else:
        print()

# 4. Generate a bill and automatically reduce stock
def generate_bill():
    med_id = input("Enter Medicine ID to buy: ")
    qty = int(input("Enter Quantity: "))
    updated_rows = []
    billed = False

    with open(FILENAME, mode="r") as file:
        reader = csv.reader(file)
        header = next(reader)
        updated_rows.append(header)

        for row in reader:
            if row[0] == med_id:
                current_stock = int(row[3])
                if current_stock >= qty:
                    total = float(row[2]) * qty
                    row[3] = str(current_stock - qty)  # Deduct sold quantity
                    billed = True
                    print("\n========== CUSTOMER RECEIPT ==========")
                    print(f"Medicine : {row[1]}")
                    print(f"Quantity : {qty}")
                    print(f"Total    : Rs. {total:.2f}")
                    print("======================================\n")
                else:
                    print(f"-> Not enough stock! Only {current_stock} left.\n")
            updated_rows.append(row)

    # Save the updated stock back into the CSV file
    if billed:
        with open(FILENAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(updated_rows)

# Main Menu Loop
def main():
    initialize_file()
    while True:
        print("=== PHARMACY MANAGEMENT APP ===")
        print("1. Add New Medicine")
        print("2. View All Medicines")
        print("3. Search Medicine")
        print("4. Generate Customer Bill")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_medicine()
        elif choice == "2":
            view_medicines()
        elif choice == "3":
            search_medicine()
        elif choice == "4":
            generate_bill()
        elif choice == "5":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
