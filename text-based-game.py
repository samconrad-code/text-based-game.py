#ROOMS + THEIR DESCRIPTIONS
rooms = {
    "Garden": "It's dark outside. Something is meowing?",
    "Library": "There is a strange book on the ground. It's guarded by a black cat.",
    "Office": "It smells like coffee. You can hear something purring in the corner of the room.",
}

# ITEMS IN EACH ROOM
items_in_rooms = {
    "Garden": ["Orange Cat", "Torch"],
    "Library": ["Black Cat", "Book"],
    "Office": ["Grey Cat", "Coffee"],
}

#ROOM CONNECTIONS
connections = {
    "Garden": ["Library"],
    "Library": ["Garden", "Office"],
    "Office": ["Garden", "Library"],
}

#INVENTORY + LOCATION HOLD
inventory = {}
current_location = "Garden"

#MAIN LOOP
while True:
    print(f"\nYou are in the {current_location}.")
    print(rooms[current_location])
    
    #LIST OF ITEMS IN CURRENT ROOM
    if items_in_rooms[current_location]:
        print(f"ITEMS: {', '.join(items_in_rooms[current_location])}")
    else:
        print("There are no items in this room.")
    
    #PLAYER ACTIONS
    print("\nActions: 'take <item>', 'move <room>', 'inventory', 'quit'")
    action = input("What will you do?: ")

    if action.startswith("take"):
        item = action.split(" ", 1)[1]
        if item in items_in_rooms[current_location]:
            inventory[item] = inventory.get(item, 0) + 1
            items_in_rooms[current_location].remove(item)
            print(f"You picked up the {item}.")
        else:
            print(f"There is no {item} here.")
    
    elif action.startswith("move"):
        room = action.split(" ", 1)[1]
        if room in connections[current_location]:
            current_location = room
            print(f"You moved to the {room}.")
        else:
            print(f"You cannot move to {room} from here.")
    
    elif action == "inventory":
        if inventory:
            print(f"You are carrying: {inventory}")
        else:
            print("Your inventory is empty.")
    
    elif action == "quit":
        print("Thank you for playing!")
        break
    
    else:
        print("Invalid action. Try again.")

    #WIN CONDITIONS
    if "Orange Cat" in inventory and "Black Cat" in inventory and "Grey Cat" in inventory:
        print("\nYou retrieved all the cats. You win!")
        break
    elif "Torch" in inventory and "Book" in inventory and "Coffee" in inventory:
        print("\nRethink your priorities.")
        break


