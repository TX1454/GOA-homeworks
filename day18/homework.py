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
print(return_the_day(6))


def shortest_word(text):
    words = text.split()
    shortest = len(words[0])
    for word in words:
        if len(word) < shortest:
            shortest = len(word)
    return shortest
print(shortest_word("hi i am 14 years old"))


def simple_beads_count(n):
    if n < 2:
        return 0
    else:
        return (n - 1) * 2
print(simple_beads_count(5))


def unique_in_order(sequence):
    result = []

    for letter in sequence:
        if not result or letter != result[-1]:
            result.append(letter)

    return result
print(unique_in_order('AAAABBBCCDAABBB'))


def bouncing_balls(h, bounce, window):
    if h <= 0 or bounce <= 0 or bounce >= 1 or window >= h:
        return -1

    count = 1
    h = h * bounce

    while h > window:
        count += 2
        h = h * bounce

    return count
print(bouncing_balls(100, 0.99, 99))

