def is_divisible(n, x):
    if not isinstance(n, int) or not isinstance(x, int): #first check if items are int
        return "Please input integer"
    if x <= 0:
        return "must be more than 0"
    if n % x == 0:
        return True
    else:
        return False
# a function takes two arguemets if n is divisble by x
# return true if it was and false if not
# if x was divisible by n woudl reutrun a whole number .. 0
# check that either x is more than 0
# check that both are int
print(is_divisible(9, 3))
print(is_divisible(7, 3))
print(is_divisible(8, 0))
print(is_divisible("seven", 4))
print(is_divisible(6, "three"))