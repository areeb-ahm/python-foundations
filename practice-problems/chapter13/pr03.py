list = [7, 14, 21, 28, 35, 42, 49, 56, 63, 70]
text = ""

for index, item in enumerate(list):
    if index == 9:
        text += f"{str(item)}"    
    else:
        text += f"{str(item)}\n"

print(text)