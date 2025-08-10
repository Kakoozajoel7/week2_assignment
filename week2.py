#empty list
my_list = []

#appended elelment
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#15 inserted as the second element
my_list.insert(1, 15)
#4
another_list = [50, 60, 70]
#5
my_list.extend(another_list)
#6
my_list.pop()
my_list.sort()

#7
index_of_30 = my_list.index(30)

print(index_of_30)