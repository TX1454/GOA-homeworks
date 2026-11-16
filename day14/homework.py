def int_numbers(numbers):
    count = 0

    for i in numbers:
        if i > 0:
            count += 1
    return count

print(int_numbers([1,2,3,4,5,6,7,8,9,10]))



def even_odd(numbers1):
    list = []

    for i in numbers1:
        if i % 2 == 0:
            list += ["even"]
        else:
             list += ["odd"]
    return list

print(even_odd([1,2,3,4,5,6,7,8,9,10]))



def stock(stock, orders):
    for i in range(len(stock)):
        if stock[i] >= orders[i]:
            stock[i] -= orders[i]
    return stock

print(stock([20,30,40], [5,10,15]))



def change_nums(numbers2):
    for i in range(len(numbers2)):
        if numbers2[i] < 0:
            numbers2[i] = 0
        else:
            numbers2[i] -= 0
    return numbers2

print(change_nums([-3,-2,7,6,-9,-5]))



def increasing(numbers3):
    count = 1
    biggest = 1

    for i in range(len(numbers3) -1):
        if numbers3[i] < numbers3[i + 1]:
            count += 1
        else:
            count = 1


        if count > biggest:
            biggest = count


           
    return biggest

print(increasing([1,9,11,5,7,3,2,4]))
   






    