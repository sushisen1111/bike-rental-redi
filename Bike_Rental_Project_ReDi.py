# %%
#Defining a function for view customers:

import csv
def view_customers():
 with open("customers.csv", "r") as file:
    customers = list(csv.DictReader(file))

 customer_id = [row["Customer ID"] for row in customers]
 customer_name =[row["Customer Name"] for row in customers]
 
 print(f"{'Customer ID':<15} {'Customer Name':<30}")
 for i in range(len(customer_id)):
   print(f"{customer_id[i]:<15} {customer_name[i]:<30}")

# %%
#Defining a fuction for adding new customers:
import csv
customers = []

with open("customers.csv", "r", newline="") as file:                                      #Read each row using the column headings
    reader = csv.DictReader(file)

    for row in reader:                                                                     # Go through the rows one at a time
        customer = {
            "Customer ID": int(row["Customer ID"]),
            "Customer Name": str(row["Customer Name"])
            }
        customers.append(customer)                                                         # Store this customer in the list

def new_customer_id():                                                                      #Function for Customer ids for new customers
    if len(customers) == 0:
        return 1
    last_id = max(int(customer["Customer ID"]) for customer in customers)                   #Looks at every customer’s ID, converts it to an integer with int(), and finds the max id number.
    return last_id+1                                                                        #Returns maximum id plus 1 for the new customer
    
def add_customer():
    customer_id = new_customer_id()                                                          #Calls new_customer_id() to get the next available ID and stores it in customer_id.
    customer_name = input(str("What is your name?: ")).strip()                               #Ask for new Customer Name

    if customer_name == "" or not customer_name.isalpha():                                   #Validating customer name(no blanks and spaced/hyphenated names)
        print("\033[1m Error: Please enter valid input.\033[0m")
        return                                                                               
    
    new_customer = {                                                                         #Created Dict to store new ids and names
        "Customer ID": customer_id,
        "Customer Name": customer_name}

    customers.append(new_customer)

    #Save the updated customer lsit

    with open("customers.csv", "w", newline="") as file:
        fieldnames = ["Customer ID", "Customer Name"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(customers)    

def search_customer():                                                                       #Function for search customer by name
    matches = []

    search_by = input( "\nSearch by\n"
                "1. Customer ID\n"
                "2. Customer Name\n"
                "Select an option (1 or 2): ").strip()
    
    if search_by == "1":
        try:                                                                                  #Try converting the typed ID into an integer
            query = int(input("Enter customer ID: ").strip())
        except ValueError:                                                                    #Run this if the input isn't a valid integer
            print("\033[1mPlease enter a numeric customer ID.\033[0m")
            return matches

        for customer in customers:
            if customer["Customer ID"] == query:
                matches.append(customer)

    

    elif search_by == "2":
        query = input("Enter all or part of the customer name: ").strip().lower()

        if query == "":
            print("\033[1mPlease enter a name to search for.\033[0m")
            return matches

        for customer in customers:
            customer_name = customer["Customer Name"].strip().lower()

            if query in customer_name:
                matches.append(customer)

    else:
        print(("\033[1mError: Please enter valid input.\033[0m"))
        return matches

    if matches:
        print(f"\n{'Customer ID':<15} {'Customer Name':<30}")

        for customer in matches:
            print(f"{customer['Customer ID']:<15} "
                  f"{customer['Customer Name']:<30}")
    else:
        print("\033[1mNo Customer Found.\033[0m")

    return matches


# %%
#Defining a function for view bikes:

def view_bikes():
 with open("bikes.csv", "r") as file:
      bikes = list(csv.DictReader(file))
   
 bike_id = [row["Bike ID"] for row in bikes]
 bike_type =[row["Bike Type"] for row in bikes]
 bike_availability =[row["Availability"] for row in bikes]
    
 print(f"{'Bike ID':<15} {'Bike Type':<30} {'Availability' :<30}")
 for i in range(len(bike_id)):
  print(f"{bike_id[i]:<15} {bike_type[i]:<30} {bike_availability[i]:<30}")

# %%
# Bike management: load bikes and add new bikes

import csv


bike_fleet = []


# Read all bikes from bikes.csv

with open("bikes.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        bike = {

            "Bike ID": int(row["Bike ID"]),

            "Bike Type": row["Bike Type"],

            "Availability": row["Availability"]

        }

        bike_fleet.append(bike)


def new_bike_id():                                                                   #function for new bike ids

    # Find the next bike ID

    if len(bike_fleet) == 0:

        return 1

    return max(int(bike["Bike ID"]) for bike in bike_fleet) + 1                         #Looks at every bike’s ID, converts it to an integer with int(), and finds the max id number.Returns maximum id plus 1


def add_bike():

    bike_type = input("Enter bike type: ").strip().title()


    # Check that the type is one of the allowed types

    if bike_type not in ["Mountain", "Road", "Hybrid"]:

        print("\033[1mError: Please enter valid bike type.\033[0m")

        return


    new_bike = {"Bike ID": new_bike_id(),"Bike Type": bike_type,"Availability": "Available"}


    bike_fleet.append(new_bike)


    # Save the updated bike list

    with open("bikes.csv", "w", newline="") as file:

        fieldnames = ["Bike ID", "Bike Type", "Availability"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(bike_fleet)


    print("Bike added successfully.")




# %%
#DEFINING FUNCTION FOR RENTING BIKES:
import csv
import ast
from datetime import datetime
rental_records = []

try:                               #Attempts to Read the File. Responsible for loading previous rental records from a CSV file into your program's memory (rental_records) every time you start the application.
    with open("rental_records.csv", "r", newline="") as file:
        contents = csv.DictReader(file)

        for row in contents:
            rental = {
                "Customer_ID": row["Customer_ID"],
                "Bike_IDs": ast.literal_eval(row["Bike_IDs"]),
                "Bike_Type": ast.literal_eval(row.get("Bike_Type","[]")),
                "Rental_Date": row.get("Rental_Date",""),
                "Return_Date": row.get("Return_Date","")}
            rental_records.append(rental)

except FileNotFoundError:                                                       #If the CSV file does not exist yet, start with an empty list
    rental_records = []

# Function to rent a bike

def rent_bikes():
    while True:
        # Find the customer by ID or name and search_customer() returns a a list of matching customers
        matches = search_customer()                     

        if not matches:
            another = input("Do you want to try again? (yes/no): ").strip().lower()
            if another != "yes":
                break
            continue

        # Select the customer automatically when there is one match
        if len(matches) == 1:
            selected_customer = matches[0]
        else:
            # If several customers match, ask for the correct customer ID
            selected_customer = None

            while selected_customer is None:                                             #Keep asking until an ID from the matching customers is entered
                try:
                    chosen_id = int(input("Enter the correct customer ID: ").strip())
                except ValueError:
                    print("\033[1mPlease enter a numeric customer ID.\033[0m")
                    continue

                for customer in matches:
                    if customer["Customer ID"] == chosen_id:
                        selected_customer = customer
                        break

                if selected_customer is None:
                    print("\033[1mPlease enter one of the customer IDs shown.\033[0m")

        # Store the customer's ID in the rental record
        customer_id = int(selected_customer["Customer ID"])

        # Keep asking for bike details until a valid rental can be made
        while True:
            rental_method = input(
                "\nHow would you like to rent bikes?\n"
                "1. Bike ID\n"
                "2. Bike Type\n"
                "3. Back to the rental system menu\n"
                "Select an option (1-3): ").strip()

            if rental_method == "1":
                bike_id_request = input("Enter Bike IDs separated by commas (101,102): ").strip()

                if bike_id_request == "":
                    print("\033[1mPlease enter at least one bike ID.\033[0m")
                    continue

                try:                                                               # Convert the comma-separated ID text into a list of integers
                    bike_ids = []
                    for bike_id in bike_id_request.split(","):
                        bike_ids.append(int(bike_id.strip()))
                except ValueError:                                                  #Handle input such as letters or empty values between commas
                    print("\033[1mPlease enter valid bike IDs separated by commas.\033[0m")
                    continue

                if len(bike_ids) == 0:                                               #Check that the list contains at least one ID
                    print("\033[1mPlease enter at least one bike ID.\033[0m")
                    continue

                if len(bike_ids) != len(set(bike_ids)):                              #Prevent the same bike ID from being entered more than once
                    print("\033[1mPlease enter each bike ID only once.\033[0m")
                    continue

                unavailable_bikes = []

                for bike_id in bike_ids:
                    bike_found = False

                    for bike in bike_fleet:
                        if bike["Bike ID"] == bike_id:
                            bike_found = True

                            if bike["Availability"].strip().lower() != "available":
                                unavailable_bikes.append(bike_id)
                            break                                                              #Stop looking once this bike ID is found

                    if not bike_found:
                        unavailable_bikes.append(bike_id)

                if unavailable_bikes:
                    print(f"\033[1mThese bikes cannot be rented: {unavailable_bikes}\033[0m")
                    continue

                break                                                                   

            elif rental_method == "2":
                bike_type = input("Enter Bike Type (Mountain/Road/Hybrid): ").strip().title()     

                if bike_type not in ["Mountain", "Road", "Hybrid"]:                            #Accept only the bike types supported by this program
                    print(
                        "\033[1mInvalid Bike Type. Please choose "
                        "Mountain, Road, or Hybrid.\033[0m"
                    )
                    continue

                try:
                    quantity = int(input("How many bikes would you like to rent? "))
                except ValueError:                                                             # Handle input that isn't a whole number
                    print("\033[1mPlease enter a whole number for the quantity.\033[0m")
                    continue

                if quantity <= 0:
                    print("\033[1mPlease enter a quantity greater than 0.\033[0m")
                    continue

                available_bikes = []                                                            #Build a list of available bikes with the requested type

                for bike in bike_fleet:
                    if (
                        bike["Bike Type"] == bike_type
                        and bike["Availability"].strip().lower() == "available"
                    ):
                        available_bikes.append(bike["Bike ID"])

                if len(available_bikes) == 0:                                                    # Retry if no bikes of this type are available
                    print(
                        f"\033[1mSorry, no {bike_type} bikes are currently available. "
                        "Please try another bike type.\033[0m")
                    
                    continue

                if len(available_bikes) < quantity:                                               # Retry if fewer bikes are available than requested
                    print(
                        f"\033[1mSorry, only {len(available_bikes)} "
                        f"{bike_type} bike(s) are available.\033[0m"
                    )
                    continue

                bike_ids = available_bikes[:quantity]
                break                                                                               # Bike selection succeeded, so leave the bike-choice loop
            elif rental_method == "3":
                return
            else:
                print("\033[1mInvalid option. Please select 1 or 2 or 3.\033[1m")
                continue

        # Mark the selected bikes as rented
        for bike_id in bike_ids:
            for bike in bike_fleet:
                if bike["Bike ID"] == bike_id:
                    bike["Availability"] = "Rented Out"
                    break

        # Save the updated bike list
        with open("bikes.csv", "w", newline="") as file:
            fieldnames = ["Bike ID", "Bike Type", "Availability"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(bike_fleet)

        rental_date = datetime.now().strftime("%d-%m-%Y")

        # Find the type of each selected bike
        bike_types = []
        for bike_id in bike_ids:
            for bike in bike_fleet:
                if bike["Bike ID"] == bike_id:
                    bike_types.append(bike["Bike Type"])
                    break

        # Save the rental using the customer's ID
        rental = {
            "Customer_ID": customer_id,
            "Bike_IDs": bike_ids,
            "Bike_Type": bike_types,
            "Rental_Date": rental_date,
            "Return_Date": ""
        }

        rental_records.append(rental)

        with open("rental_records.csv", "w", newline="") as file:
            fieldnames = [
                "Customer_ID",
                "Bike_IDs",
                "Bike_Type",
                "Rental_Date",
                "Return_Date"
            ]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rental_records)

        print("\nRental completed successfully!")
        print(f"Customer ID: {customer_id}")
        print(f"Rented Bike IDs: {bike_ids}")
        print(f"Bike Types: {bike_types}")
        print(f"Rental Date: {rental_date}")

        another = input(
            "\nDo you want to register another rental? (yes/no): "
        ).strip().lower()

        if another != "yes":
            print("Returning to Rental Records Menu")
            break





# %%
#DEFINING A FUNCTION FOR RETURN BIKE:


def return_bikes():

    while True:

        customer_id = input("Enter your customer ID number: ").strip()

        # Check Customer Exists

        customer_found = False

        for customer in customers:

            if str(customer["Customer ID"]) == customer_id:

                customer_found = True
                break

        if customer_found == False:

            print("\033[1mCustomer ID not found.\033[0m")

            another = input("Do you want to try again? (yes/no): ").strip().lower()

            if another != "yes":
                break

            continue

        # Check Customer has Rentals

        rental_found = False

        for rental in rental_records:

            if str(rental["Customer_ID"]) == customer_id:

                rental_found = True
                break

        if rental_found == False:

            print("\033[1mThis customer has no active rentals.\033[0m")

            another = input("Do you want to try again? (yes/no): ").strip().lower()

            if another != "yes":
                break

            continue

        # Enter Bike IDs to Return

        bike_id_return = input("Enter Bike IDs to return (101,102):").strip()

        bike_ids_ret = [int(bike_id.strip()) for bike_id in bike_id_return.split(",")]

        invalid_bikes = []

        # Check Bikes belong to customer

        for bike_id in bike_ids_ret:

            bike_found = False

            for rental in rental_records:

                if (str(rental["Customer_ID"]) == customer_id and bike_id in rental["Bike_IDs"]):

                    bike_found = True
                    break

            if bike_found == False:

                invalid_bikes.append( bike_id)

        # Invalid return attempt

        if invalid_bikes:

            print(f"\033[1mThese bikes are not rented by Customer {customer_id}:{invalid_bikes}\033[0m")

        else:

            # Update bike availability

            for bike_id in bike_ids_ret:

                for bike in bike_fleet:

                    if bike["Bike ID"] == bike_id:

                        bike["Availability"] = "Available"

            # Save bikes.csv

            with open( "bikes.csv","w", newline="") as file:

                fieldnames = ["Bike ID","Bike Type", "Availability"]

                writer = csv.DictWriter( file,fieldnames=fieldnames)

                writer.writeheader()

                writer.writerows(bike_fleet )

            # Update rental records

            for rental in rental_records:

                if (str(rental["Customer_ID"])== customer_id):

                    rental["Bike_IDs"] = [bike_id for bike_id in rental["Bike_IDs"] if bike_id not in bike_ids_ret ]

                    # Update Bike Types

                    updated_bike_types = []

                    for bike_id in rental["Bike_IDs"]:

                        for bike in bike_fleet:

                            if bike["Bike ID"] == bike_id:

                                updated_bike_types.append(bike["Bike Type"] )

                    rental["Bike_Type"] = (updated_bike_types)

            # Add Return Date

            for rental in rental_records:

                if (str(rental["Customer_ID"]) == customer_id):

                    if len(rental["Bike_IDs"]) == 0:

                        rental["Return_Date"] = (datetime.now().strftime("%d-%m-%Y"))

            # Save rental records

            with open("rental_records.csv","w", newline="") as file:

                fieldnames = ["Customer_ID", "Bike_IDs", "Bike_Type","Rental_Date", "Return_Date"]

                writer = csv.DictWriter( file,fieldnames=fieldnames)

                writer.writeheader()

                writer.writerows(rental_records)

            print(
                "\nBikes returned successfully!"
            )

            print( f"Customer ID: {customer_id}")

            print(f"Returned Bike IDs: " f"{bike_ids_ret}" )

        another = input("\nDo you want to register another return? (yes/no): ").strip().lower()

        if another != "yes":

            print( "Returning to Rental Records Menu" )

            break

# %%
#DEFINING CUSTOMER ALLOCATED BIKES:

def customer_allocated_bikes(rental_records):

    find_cust_id = input("Enter Customer ID: ").strip()

    ##This code checks if the Customer ID exists in the customer list
    customer_exists = any(str(customer["Customer ID"]) == find_cust_id for customer in customers)

    if not customer_exists:
        print(f"\033[1mError: Customer ID {find_cust_id} not found.\033[0m")
        return

    ##This code finds the active rentals for existing customers
    customer_rentals = []

    for record in rental_records:

        if str(record["Customer_ID"]) == find_cust_id and record.get("Return_Date", "") == "":
            customer_rentals.append(record)

    ##This part handles cases where customer exists but has no active rentals
    if not customer_rentals:

        print(f"\033[1mThe customer with (ID {find_cust_id}) has no active rentals. \033[0m")
        return

    ## This displays the active rentals by the customer who the bike company has searched for
    print( f"\nBikes currently rented by customer {find_cust_id}:")

    for rental in customer_rentals:

        print( f"\nRental Date: "f"{rental['Rental_Date']}")

        bike_ids = rental["Bike_IDs"]

        bike_types = rental["Bike_Type"]

       
        for i in range(len(bike_ids)):

            print(f"Bike ID: {bike_ids[i]} | "f"Bike Type: {bike_types[i]}" )
        
        print(f"\nTotal Bikes Rented:" f"{len(bike_ids)}")


# %%
def view_rental_records():

    if len(rental_records) == 0:
        print("\033[1mThere are no rental records to show.\033[1m")
        return

    print("\n===== All Rental Records =====")

    print(
        f"{'Customer ID':<30}"
        f"{'Customer Name':<30}"
        f"{'Bike IDs':<30}"
        f"{'Bike Types':<30}"
        f"{'Rental Date':<30}"
        f"{'Return Date':<40}"
        f"{'Status':<24}"
    )

    print("-" * 420)

    for rental in rental_records:

        # Find the customer's name using their ID
        customer_name = "Unknown"

        for customer in customers:
            if str(customer["Customer ID"]).strip() == str(rental["Customer_ID"]).strip():
                customer_name = customer["Customer Name"]
                break

        return_date = rental.get("Return_Date", "")

        if return_date == "":
            return_date = "Not returned yet"
            status = "Active"
        else:
            status = "Returned"

        print(
            f"{str(rental['Customer_ID']):<30}"
            f"{customer_name:<30}"
            f"{str(rental['Bike_IDs']):<30}"
            f"{str(rental['Bike_Type']):<30}"
            f"{rental.get('Rental_Date', ''):<30}"
            f"{return_date:<40}"
            f"{status:<24}"
        )

# %%
# Defining main menu for Bike Rental System:

def customer_menu():
    while True:
 
        customer_choice = input("What would you like to do?\n""1. View Customers\n""2. Add Customer\n""3. Search Customer\n""4. Back to the main menu\n""Select an option (1-4): ")
        if customer_choice == "1":
            view_customers()
        elif customer_choice == "2":
            add_customer()
        elif customer_choice == "3":
            search_customer()
        elif customer_choice == "4":
            break
        else:
            print("\033[1mInvalid choice. Please try again.\033[0m")
 
 
def bike_menu():
    while True:
        
        bike_choice = input("What would you like to do?\n""1. View Bikes\n""2. Add Bike\n""3. Back to the main menu\n""Select an option (1-3):")
        if bike_choice == "1":
            view_bikes()
        elif bike_choice == "2":
            add_bike()
        elif bike_choice == "3":
            break
        else:
            print("\033[1mInvalid choice. Please try again.\033[0m")


def rental_records_menu():
    while True:
        rental_choice = input("What would you like to do?\n""1. Rent Bikes\n""2. Return Bikes\n""3. Customer Allocated Bikes\n""4. View Rental Records\n""5. Back to the main menu\n""Select an option (1-5):")
        if rental_choice == "1":
            rent_bikes()
        elif rental_choice == "2":
            return_bikes()
        elif rental_choice == "3":
            customer_allocated_bikes(rental_records)
        elif rental_choice == "4":
            view_rental_records()
        elif rental_choice == "5":   
           break
        else:
            print("\033[1mInvalid choice. Please try again.\033[0m")          


 
def main_menu():
    print("Hello! Welcome to Our Bike Rental System")
    while True:
       
        print("\033[1m===== Bike Rental System =====\033[0m")
        print("1. Customer Management")
        print("2. Bike Management")
        print("3. Rental System")
        print("4. Exit")
 
        main_menu_choice = input("Enter your choice from the Main Menu (1-4): ")
 
        if main_menu_choice == "1":
            customer_menu()
        elif main_menu_choice == "2":
            bike_menu()
        elif main_menu_choice == "3":
            rental_records_menu()
        elif main_menu_choice == "4":
            print("Exiting Program")  
            break
        else:
           print("\033[1mInvalid choice. Please try again.\033[0m")
 
 
main_menu()
print("Thank you! Have a Nice Day.")






