
# Import file of dictionary and datetime
import json
from datetime import date, datetime


#Function that reads through the plants and returns overdue
def get_overdue_plants(plants):
    today = date.today()
    overdue_plants = []
    
    for plant in plants:
        last_watered_date = datetime.strptime(
        plant["last_watered"], "%Y-%m-%d"
        ).date()
        days_since_watered = (today - last_watered_date).days
        days_overdue = days_since_watered - plant["watering_frequency"]


        if days_since_watered >= plant["watering_frequency"]:
            overdue_plants.append({"plant": plant, "days_overdue": days_overdue})
    return overdue_plants




        
#Function to ask input, validate and return the plant marked water
def get_valid_user_choice(overdue_plants):

    #Loop until I get a valid result
    while True:
        choice = input("Watered a plant today? Type in the number: ")


        #Validation Check:
        if not choice.isdigit():
            print("Invalid input. Please type in a number")
            continue

        choice = int(choice)    
        if choice < 1 or choice > len(overdue_plants):
            print(f"Please type a number between 1 and {len(overdue_plants)}")
            continue

        else:
            selected_plant = overdue_plants[choice - 1]
            return selected_plant
        


                    
#Function to handle validation when asking user to update plants
def ask_yes_no(question):

    while True:

        answer = input(question)
        answer = answer.strip().upper()
  

        if answer == "Y":
            return "Y"

        elif answer == "N":
            return "N"
        
        else:
            print("Please type Y or N: ")





#Function to Update json file 
def save_plants(plants): 
    with open("data.json", "w") as file:
        json.dump(plants,file)





#Function for watering plants
def water_plants(plants):
    today = date.today()
    overdue_plants = get_overdue_plants(plants)
    if overdue_plants:
        
        while overdue_plants: 

            print("Plants that need watering: \n")

            for index , plant_info in enumerate(overdue_plants, start = 1):
                print(f"{index}. {plant_info['plant']['name']}: {plant_info['days_overdue']}")

            selected_plant = get_valid_user_choice(overdue_plants)
            selected_plant["plant"]["last_watered"] = today.strftime("%Y-%m-%d")
            overdue_plants.remove(selected_plant)

            if not overdue_plants:
                print("All plants are watered for today!")
                break

        
            else:
                answer = ask_yes_no("Do you want to continue? Y or N: ")
                if answer == "N":
                    break



        save_plants(plants)

    #if we don't have overdue plants
    else:
        print("All plants are happy 🌿")





#Function to display main menu
def show_menu():
    print("1. Water plants")
    print("2. Add plants")
    print("3. Remove Plants")
    print("4. Exit")




#Function to display plants status
def display_status(plants):
    overdue_plants = get_overdue_plants(plants)
    if not overdue_plants:
        print("All plants are happy 🌿")
    else: 
        print("Today's tasks:")
        for plant_info in overdue_plants:
            print(f"{plant_info['plant']['name']}: {plant_info['days_overdue']} days overdue")



#Function to display main menu 
def main():
    with open("data.json", "r") as file:
        plants = json.load(file)

    while True: 
        display_status(plants)
        show_menu()
        choice = input("Select an option: ")

        if choice == "1":
            water_plants(plants)

        elif choice == "2":
            add_plant(plants)

        elif choice == "3":
            print("Remove plant feature coming soon.")

        elif choice == "4":
            print("Goodbye 🌿")
            break


        else:
            print("invalid choice")


#Function to add plant 
def add_plant(plants):
    plant_name = input("What is the name of the plant? ")
    
    while True:
        watering_freq = input("How often does this plant need water in days? ")
        #Validation Check:
        if watering_freq.isdigit():
            watering_freq = int(watering_freq)
            break
        else: 
            print("Invalid input")
    today = date.today()

    new_plant = {
        "name" : plant_name, "watering_frequency" : watering_freq, "last_watered" : today.strftime("%Y-%m-%d")
    }

    plants.append(new_plant)
    save_plants(plants)
    print(f"{plant_name} added successfully 🌿")

#Execute main
if __name__ == "__main__":
    main()