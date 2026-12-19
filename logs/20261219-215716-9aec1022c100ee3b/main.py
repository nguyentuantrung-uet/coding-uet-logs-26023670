nested_list = eval(input())
flat_list = []
for sublist in nested_list:
  for item in sublist:
    flat_list.append(item)
print(flat_list)