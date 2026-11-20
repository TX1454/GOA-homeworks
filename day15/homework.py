games = ["CS2", "Black Myth: Wukong", "Fortnite"]
print(games)

games.append("Red Dead Redemption 2")
print(games)


guests = ["Luka", "Gio", "Saba", "nika", "dachi"]
print(len(guests))

guests.append("Daviti")
print(len(guests))


shopping_list = ["mlik", "cheese", "meat", "potato", "cucember"]

print(shopping_list)

shopping_list.pop()
print(shopping_list)

shopping_list.append("tomato")
shopping_list.append("carrot")
print(shopping_list)


students = ["Gio", "Lazare", "Luka", "nika", "Levani", "Lasha"]
print(len(students))

students.pop()
print(students)

students.append("Archi")
students.append("Andria")
print(students)


def manage_list():
    numbers = [1,11,111]

    new_num = int(input("enter new_num: "))

    numbers.append(new_num)

    numbers.pop()

    print(len(numbers))

    print(numbers)

manage_list()







