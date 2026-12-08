"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}



# Set the player's starting room
current_room = "Great Hall"

# Create the gameplay loop
while True:
    print("\nYou are in the", current_room)

    # Get the player's movement command
    command = input("Enter a direction (north, south, east, west) or exit: ").lower()

    # Exit the game
    if command == "exit":
        print("Thanks for playing!")
        break

    # Move to another room
    elif command in rooms[current_room]:
        current_room = rooms[current_room][command]
        print("You moved to the", current_room)

    # Handle invalid directions
    else:
        print("You cannot go that way. Try another direction.")

