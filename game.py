import random
import time
import sys
import json

RED = '\033[91m'
BLUE = '\033[94m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def type_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def start_investigation():
    with open('clues.json', 'r') as f:
        data = json.load(f)

    names = data['names']
    rooms = data['rooms']
    weapons = data['weapons']

    random.shuffle(names)
    random.shuffle(rooms)
    random.shuffle(weapons)

    victim = names[0]
    killer = names[1]
    innocent1 = names[2]
    innocent2 = names[3]
    
    suspects = [killer, innocent1, innocent2]
    random.shuffle(suspects)

    murder_room = rooms[0]
    killer_fake_room = rooms[1]
    innocent1_room = rooms[2]
    innocent2_room = rooms[3]

    murder_weapon = weapons[0]
    innocent1_weapon = weapons[1]
    innocent2_weapon = weapons[2]

    house_map = {}
    for r in rooms:
        house_map[r] = {"clue": "", "searched": False}

    house_map[murder_room]["clue"] = f"{murder_weapon}"
    house_map[innocent1_room]["clue"] = f"{innocent1_weapon}"
    house_map[innocent2_room]["clue"] = f"{innocent2_weapon}"

    alibis = {}
    alibis[innocent1] = f"I was alone in the {innocent1_room}. I had my {innocent1_weapon} with me the entire time."
    alibis[innocent2] = f"I was reading in the {innocent2_room}. My {innocent2_weapon} never left my side."
    alibis[killer] = f"I didn't do it! I was in the {killer_fake_room} practicing with my {murder_weapon}."

    hours_left = 10
    current_room = rooms[4]
    inventory = []

    print("==================================================")
    type_print(f"{RED}CRIME REPORT: {victim} was found dead in the {murder_room}.{RESET}", 0.05)
    type_print("The suspects are trying to flee the state.", 0.04)
    type_print("You have exactly 10 hours to search the house and find the killer.", 0.04)
    print("==================================================\n")
    time.sleep(1)

    while hours_left > 0:
        print(f"\n{YELLOW}[ Clock: {hours_left} hours remaining ]{RESET}")
        print(f"You are currently standing in the {BLUE}{current_room}{RESET}.")
        print("1. Move to a different room (Takes 1 hour)")
        print("2. Search the current room (Takes 2 hours)")
        print("3. Interview a suspect (Takes 1 hour)")
        print("4. Check your inventory (Takes 0 hours)")
        print("5. Make an official accusation")
        
        choice = input("Action: ")

        if choice == "1":
            print("\nWhere do you want to go?")
            for i in range(len(rooms)):
                print(f"{i+1}. {rooms[i]}")
            
            room_choice = input("Enter room number: ")
            
            if room_choice.isdigit() and 1 <= int(room_choice) <= len(rooms):
                current_room = rooms[int(room_choice)-1]
                hours_left -= 1
                type_print(f"Walking down the hall to the {current_room}...")
            else:
                print("Invalid input.")

        elif choice == "2":
            if house_map[current_room]["searched"]:
                print("You have already searched this room. There is nothing else here.")
            else:
                type_print("Tearing the room apart looking for clues...", 0.04)
                hours_left -= 2
                house_map[current_room]["searched"] = True
                
                found_clue = house_map[current_room]["clue"]
                if found_clue != "":
                    type_print(f"{GREEN}Success! You found a {found_clue} hidden in the room.{RESET}", 0.05)
                    inventory.append(found_clue)
                else:
                    print("You wasted your time. The room is perfectly clean.")

        elif choice == "3":
            print("\nWho do you want to bring in for questioning?")
            for i in range(len(suspects)):
                print(f"{i+1}. {suspects[i]}")
            
            suspect_choice = input("Enter suspect number: ")
            
            if suspect_choice.isdigit() and 1 <= int(suspect_choice) <= len(suspects):
                chosen_suspect = suspects[int(suspect_choice)-1]
                hours_left -= 1
                type_print(f"\n{chosen_suspect} sits down and says: \"{alibis[chosen_suspect]}\"", 0.04)
            else:
                print("Invalid input.")

        elif choice == "4":
            print("\n--- EVIDENCE POCKETS ---")
            if len(inventory) == 0:
                print("You haven't found any evidence yet.")
            else:
                for item in inventory:
                    print(f"- {item}")
            print("------------------------")

        elif choice == "5":
            print("\nThis is it. Who are you putting in handcuffs?")
            for i in range(len(suspects)):
                print(f"{i+1}. {suspects[i]}")
            
            accuse_choice = input("Enter the number of the killer: ")
            
            if accuse_choice.isdigit() and 1 <= int(accuse_choice) <= len(suspects):
                guess = suspects[int(accuse_choice)-1]
                
                if guess == killer:
                    type_print(f"\n{GREEN}YOU CAUGHT THEM!{RESET}", 0.06)
                    time.sleep(0.5)
                    type_print(f"{killer} lied about having the {murder_weapon} in the {killer_fake_room}.", 0.05)
                    type_print(f"The evidence proved they actually left it in the {murder_room} after the murder.", 0.05)
                    print("Case Closed. You win!")
                    break
                else:
                    type_print(f"\n{RED}DISASTER!{RESET}", 0.06)
                    time.sleep(0.5)
                    type_print(f"You arrested {guess}, but they were innocent.", 0.05)
                    type_print(f"The real killer was {killer}. They slipped away while you were distracted.", 0.05)
                    print("Game Over.")
                    break
            else:
                print("Invalid choice.")
        else:
            print("Please enter a valid number.")

    if hours_left <= 0:
        type_print(f"\n{RED}TIME IS UP!{RESET}", 0.08)
        type_print(f"You took too long. The killer, {killer}, has boarded a flight out of the country.", 0.05)
        print("You are fired. Game Over.")

start_investigation()