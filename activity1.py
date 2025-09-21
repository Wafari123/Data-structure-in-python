first=['apple','guava','mango','banana','kiwi']

print("Lenght of list:",len(first))
print("First Element:",first[0])
print("Last Element:",first[-1])

first.append('Papaya')
print("Updated List")

first.remove('guava')
print("Updated list:",first)

first.sort()
print("Sorted List:",first)

first.pop(1)
print("Updated List:",first)

first.reverse()
print("Reversed List:",first)