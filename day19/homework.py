def is_string_uppercase(text):
    for i in text:
        if "a" <= i and i <= "z":
            return False
        else:
            return True
print(is_string_uppercase("GIORGI"))



def return_the_day(number):
    if number == 1:
        return "Sunday"
    elif number == 2:
        return "Monday"
    elif number == 3:
        return "Tuesday"
    elif number == 4:
        return "Wednesday"
    elif number == 5:
        return "Thursday"
    elif number == 6:
        return "Friday"
    elif number == 7:
        return "Saturday"
    else:
        return "Wrong, please enter a number between 1 and 7"
print(return_the_day(2))



def convert_number_to_string(number):
    return str(number)
print(convert_number_to_string(321))




