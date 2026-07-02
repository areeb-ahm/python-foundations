list_ = [23, 55, 66, 22, 64, 45, 35]

new_list = list(filter(lambda x: x % 5 == 0, list_))

print(new_list)