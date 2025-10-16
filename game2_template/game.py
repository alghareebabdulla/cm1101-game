#!/usr/bin/python3

from map import rooms
from player import *
from items import *
from gameparser import *


def list_of_items(items):
    """Return a comma-separated string of item names."""
    return ", ".join(item["name"] for item in items)


def print_room_items(room):
    """Print items lying in the room, followed by a blank line (if any)."""
    if room.get("items"):
        print(f"There is {list_of_items(room['items'])} here.")
        print()


def print_inventory_items(items):
    """Print inventory items nicely: 'You have ...' followed by a blank line."""
    if items:
        print(f"You have {list_of_items(items)}.")
        print()


def print_room(room):
    """Display room name, description, and any items in the room."""
    print()
    print(room["name"].upper())
    print()
    print(room["description"])
    print()
    print_room_items(room)


def exit_leads_to(exits, direction):
    """Return the name of the room into which this exit leads."""
    return rooms[exits[direction]]["name"]


def print_exit(direction, leads_to):
    """Print a single exit option line."""
    print("GO " + direction.upper() + " to " + leads_to + ".")


def print_menu(exits, room_items, inv_items):
    """Display all available actions for the player."""
    print("You can:")

    # Exits
    for direction in exits:
        print_exit(direction, exit_leads_to(exits, direction))

    # Room items → TAKE
    for item in room_items:
        print(f"TAKE {item['id'].upper()} to take {item['name']}.")

    # Inventory items → DROP
    for item in inv_items:
        print(f"DROP {item['id'].upper()} to drop {item['name']}.")

    print("What do you want to do?")


def is_valid_exit(exits, chosen_exit):
    """Return True if chosen_exit is a valid exit direction."""
    return chosen_exit in exits


def execute_go(direction):
    """Move the player to another room if the exit is valid."""
    global current_room
    exits = current_room["exits"]
    if is_valid_exit(exits, direction):
        current_room = move(exits, direction)
    else:
        print("You cannot go there.")


def execute_take(item_id):
    """Move an item from the current room to the player's inventory."""
    for item in list(current_room.get("items", [])):
        if item["id"] == item_id:
            current_room["items"].remove(item)
            inventory.append(item)
            print(f"You took the {item['name']}.")
            return
    print("You cannot take that.")


def execute_drop(item_id):
    """Move an item from the player's inventory to the current room."""
    for item in list(inventory):
        if item["id"] == item_id:
            inventory.remove(item)
            current_room.setdefault("items", []).append(item)
            print(f"You dropped the {item['name']}.")
            return
    print("You cannot drop that.")


def execute_command(command):
    """Interpret and execute the player's command."""
    if len(command) == 0:
        return

    if command[0] == "go":
        if len(command) > 1:
            execute_go(command[1])
        else:
            print("Go where?")

    elif command[0] == "take":
        if len(command) > 1:
            execute_take(command[1])
        else:
            print("Take what?")

    elif command[0] == "drop":
        if len(command) > 1:
            execute_drop(command[1])
        else:
            print("Drop what?")

    else:
        print("This makes no sense.")


def menu(exits, room_items, inv_items):
    """Show menu, get player's input, and return it as a list of words."""
    print_menu(exits, room_items, inv_items)
    user_input = input("> ")
    normalised_user_input = normalise_input(user_input)
    return normalised_user_input


def move(exits, direction):
    """Return the room object corresponding to the chosen direction."""
    return rooms[exits[direction]]


def main():
    """Main game loop."""
    while True:
        # Display room info and player inventory
        print_room(current_room)
        print_inventory_items(inventory)

        # Get command
        command = menu(current_room["exits"], current_room["items"], inventory)

        # Execute command
        execute_command(command)


if __name__ == "__main__":
    main()