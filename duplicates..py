my_list = [1, 2, 3, 4, 1, 2, 5]

duplicates = []
for item in my_list:
    if my_list.count(item) > 1:
        duplicates.append(item)

print("Duplicate elements:", duplicates)
