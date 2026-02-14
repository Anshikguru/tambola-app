import random
import time


def make_ticket(numbers):
    ticket = []
    index = 0
    for i in range(3):
        row = []
        for j in range(5):
            row.append(numbers[index])
            index += 1
        ticket.append(row)
    return ticket



def get_valid_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"❌ Value must be at least {min_val}.")
            elif max_val is not None and value > max_val:
                print(f"❌ Value must be at most {max_val}.")
            else:
                return value
        except:
            print("❌ Please enter a valid number.")



def create_main_ticket():

    print("\nChoose ticket creation mode:")
    print("1 - Auto Generate")
    print("2 - Choose 5 numbers (rest auto)")
    print("3 - Full Manual")

    choice = input("Enter choice: ").strip()

    if choice == "1":
        numbers = random.sample(range(1, 51), 15)

    elif choice == "2":
        chosen = set()
        print("\n🎯 Enter 5 unique lucky numbers (1-50)")
        while len(chosen) < 5:
            num = get_valid_int(f"Enter number {len(chosen)+1}: ", 1, 50)
            if num not in chosen:
                chosen.add(num)
            else:
                print("❌ Duplicate number!")

        remaining_pool = list(set(range(1, 51)) - chosen)
        auto_numbers = random.sample(remaining_pool, 10)
        numbers = list(chosen) + auto_numbers

    elif choice == "3":
        chosen = set()
        print("\n🎯 Enter 15 unique numbers (1-50)")
        while len(chosen) < 15:
            num = get_valid_int(f"Enter number {len(chosen)+1}: ", 1, 50)
            if num not in chosen:
                chosen.add(num)
            else:
                print("❌ Duplicate number!")
        numbers = list(chosen)

    else:
        print("Invalid choice. Auto generating ticket.")
        numbers = random.sample(range(1, 51), 15)

    return make_ticket(numbers)



def create_random_ticket():
    numbers = random.sample(range(1, 51), 15)
    return make_ticket(numbers)



def display_ticket(ticket):
    for row in ticket:
        for num in row:
            print(f"{str(num).rjust(3)}", end=" ")
        print()
    print()



def draw_number(remaining_numbers, mode):

    if mode == "auto":
        input("\nPress ENTER to draw number...")
        print("🎲 Drawing", end="")
        for _ in range(3):
            print(".", end="", flush=True)
            time.sleep(0.5)
        number = random.choice(remaining_numbers)

    else:
        while True:
            number = get_valid_int("\nEnter number to draw (1-50): ", 1, 50)
            if number not in remaining_numbers:
                print("❌ Already drawn! Choose another number.")
            else:
                break

    remaining_numbers.remove(number)
    print(f"\n🔥 Number Called: {number}")
    return number



def play_game(players, names, mode):

    remaining_numbers = list(range(1, 51))
    match_count = [0] * len(players)

    print("\n🎉 GAME STARTED 🎉")

    while True:

        number = draw_number(remaining_numbers, mode)

        for i in range(len(players)):
            for r in range(3):
                for c in range(5):
                    if players[i][r][c] == number:
                        players[i][r][c] = " X"
                        match_count[i] += 1
                        print(f"✅ {names[i]} matched! Total: {match_count[i]}")

        print("\n📊 Current Scores:")
        for i in range(len(names)):
            print(f"{names[i]} → {match_count[i]}")

        print("Numbers remaining:", len(remaining_numbers))

        for i in range(len(match_count)):
            if match_count[i] >= 5:
                print(f"\n🏆 {names[i]} WINS THE GAME! 🏆")

                see_ticket = input("Do you want to see winner ticket? (yes/no): ").strip().lower()
                if see_ticket == "yes":
                    display_ticket(players[i])

                print("\nFinal Scores:")
                for j in range(len(names)):
                    print(f"{names[j]} → {match_count[j]}")
                return

        if not remaining_numbers:
            print("\nAll numbers finished. Game Draw!")
            return



print("🎯 Welcome to Python Tambola 🎯")

# Safe Player Count Input
num_players = get_valid_int("Enter total number of players (including you): ", 1)

names = []
players = []

main_name = input("Enter YOUR name: ").strip()
if main_name == "":
    main_name = "Player1"

names.append(main_name)
players.append(create_main_ticket())

print(f"\n🎫 {main_name}'s Ticket:")
display_ticket(players[0])

for i in range(1, num_players):
    name = input(f"Enter name of Player {i+1}: ").strip()
    if name == "":
        name = f"Player{i+1}"
    names.append(name)
    players.append(create_random_ticket())

choice = input("\nDo you want to see other players' tickets? (yes/no): ").strip().lower()
if choice == "yes":
    for i in range(1, len(players)):
        print(f"\n🎫 {names[i]}'s Ticket:")
        display_ticket(players[i])

print("\nChoose Draw Mode:")
print("1 - Auto")
print("2 - Manual")

draw_choice = input("Enter choice: ").strip().lower()

if draw_choice in ["1", "auto"]:
    mode = "auto"
elif draw_choice in ["2", "manual"]:
    mode = "manual"
else:
    print("Invalid choice. Defaulting to Auto.")
    mode = "auto"

play_game(players, names, mode)
