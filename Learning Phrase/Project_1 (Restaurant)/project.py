import math
def restaurant_facility():

# declaired variable

    reservation_code = 1234
    total_space_available = 1000
    chairs_per_table = 10
    extra_item = ["Salt", "Sugar", "Fennel seeds", "Chips"]
    total_quantity_of_extra_item_served_per_table = 75
    total_number_of_table_remained_withoutextra_items = 0
    try:

# Getting input of total number of people
            
        num_input = int(input("Enter total number of people: "))
        if type(num_input) == int:
            print(f"Total number of people = {num_input}")
        else:
            num_input = int(input("Enter total number of people again: "))
                    
        
# Checking the total number of space available

        if num_input <= total_space_available:
            print("Ok We have enough space, Please come")
            total_tables_required = math.ceil(num_input / chairs_per_table)
            print(f"It will take {total_tables_required} tables of space.")
        else:
            print("Sorry there is not that much space in the restaurant.")
            print(f"We have space of {(total_space_available)} people only.")
            print("It will take 100 tables of space")

# Checking has reservation

        has_reservation = input("Do you have reservation Yes/No: ").capitalize()
        if has_reservation == "Yes":
            entered_code = int(input("Enter your reservation code: "))
            if entered_code == reservation_code:
                print("Yes there is a reservation, Ok please come in.")
            else:
                   print("This code is invalid")
        else:
            print("Ok")

# Checking the available extra item
        while True:
            if total_tables_required > 75:
                total_number_of_table_remained_withoutextra_items = total_tables_required - total_quantity_of_extra_item_served_per_table
                print(f"Sorry, We cannot serve extra items for {total_number_of_table_remained_withoutextra_items} tables")
                get_input_for_extra_items = input("Is it fine Yes/No: ")
                while True: 
                    if get_input_for_extra_items == "Yes" or get_input_for_extra_items == "yes":
                        print("Thanks, Please take your seat.")
                        break
                    elif get_input_for_extra_items == "No" or get_input_for_extra_items == "no":
                        get_input_for_extra_items_two = input(f"So, you have to pay extra for {total_number_of_table_remained_withoutextra_items} tables 1$ per table is it Ok Yes/No: ")
                        if get_input_for_extra_items_two == "yes":
                            print(f"{total_number_of_table_remained_withoutextra_items}$ is added to your bill, so please take your seat.")
                            break
                        else:
                            print(f"We will not serve extra item for {total_number_of_table_remained_withoutextra_items} tables, so please take your seat.")
                            break
                    else:
                        print("This input is invalid, try again")
            if total_tables_required <= 75:
                print("Please take your seat.")
                break
            elif True:
                break  
        
    except ValueError:
            print("Invalid value")

restaurant_facility()