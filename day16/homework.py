def repeat_str(n,s):
    return n * s

print(repeat_str(9, "hi"))


def  remove_characters(word):
    return word[1:-1]
print(remove_characters("giooo"))


def squere_sum(numbers):
    total = 0
    for num in numbers:
        total += num ** 2
    return total
print(squere_sum([2,3,5]))


def the_smallest_integer(nums):
    smallest = nums[0]
    for num in nums:
        if num < smallest:
            smallest = num
    return smallest
print(the_smallest_integer([99,45,23,14]))


def string_to_number(str):
    return int(str)
print(string_to_number("10"))



