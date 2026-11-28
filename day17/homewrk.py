def discount(price, percent):
    return price * (100 - percent) / 100
print(discount(50, 10))


def shipping_cost(price):
    if price >= 100:
        print("free delyvery")
    else:
        print("delyvery price is 10 GEL")
shipping_cost(99)        


def find_max(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
print(find_max(3, 5, 0))


def check_password(password):
    if password == "python123":
        return "Correct password"
    else:
        return  "Wrong password"
print(check_password("python123"))


def calculate_salary(hours, payment):
    return hours * payment
print(calculate_salary(8, 300))
