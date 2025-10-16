#!/usr/bin/python3

from map import rooms
import string

def remove_punct(text):
    """
    This function is used to remove all punctuation marks from a string.
    Spaces do not count as punctuation and should not be removed.
    The function takes a string and returns a new string which does not
    contain any punctuation.
    """
    return "".join(ch for ch in text if ch not in string.punctuation)


def remove_spaces(text):
    """
    This function is used to remove leading and trailing spaces from a string.
    It takes a string and returns a new string which does not have leading and
    trailing spaces.
    """
    return text.strip()


def normalise_input(user_input):
    """
    This function removes all punctuation, leading and trailing spaces
    from a string, and converts the string to lower case.
    """
    no_punct = remove_punct(user_input)
    no_spaces = remove_spaces(no_punct)
    return no_spaces.lower()


def display_room(room):
    """
    This function takes a room as an input and nicely displays its name
    and description.
    """
    print()
    print(room["name"].upper())
    print()
    print(room["description"])
    print()


def exit_leads_to(exits, direction):
    """
    This function takes a dictionary of exits and a direction
    and returns the name of the room into which this exit leads.
    """
    return rooms[exits[direction]]["name"]


def print_menu_line(direction, leads_to):
    """
    This function prints a line of a menu of exits.
    It takes two strings: a direction and the name of the room into which it leads.
    """
    print(f"Go {direction.upper()} to {leads_to}.")


def print_menu(exits):
    """
    This function displays the menu of available exits to the player.
    """
    print("You can:")
    for direction in exits:
        destination = exit_leads_to(exits, direction)
        print_menu_line(direction, destination)
    print()
    print("Where do you want to go?")


def is_valid_exit(exits, user_input):
    """
    This function checks, given a dictionary "exits" and a player's choice,
    whether the player has chosen a valid exit.
    It returns True if the exit is valid, and False otherwise.
    """
    return user_input in exits


def menu(exits):
    """
    This function displays the menu of exits, prompts the player to type
    a name of an exit, normalises the input, and checks if it is valid.
    It repeats until the player enters a valid choice.
    """
    while True:
        print_menu(exits)
        choice = input("> ")
        choice = normalise_input(choice)
        if is_valid_exit(exits, choice):
            return choice


def move(exits, direction):
    """
    This function returns the room into which the player will move if,
    from a dictionary "exits", they choose a valid direction.
    """
    target_room_id = exits[direction]
    return rooms[target_room_id]


def main():
    # Start game at the reception
    current_room = rooms["Reception"]

    # Main game loop
    while True:
        display_room(current_room)

        # What are the possible exits from the current room?
        exits = current_room["exits"]

        # Show the menu with exits and ask the player
        direction = menu(exits)

        # Move the protagonist (update the current room)
        current_room = move(exits, direction)


if __name__ == "__main__":
    main()