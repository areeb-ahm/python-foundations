from functools import reduce

my_list = [2, 5, 2, 64, 22, 67, 77]

max_num = reduce(lambda a, b: a if a > b else b, my_list)

print(max_num)