
list1 = [1,5,9,7,8,7]

thistuple = (1,9,8,"Oznu",True,9)
thistuple2 = (103,2,4,"Oznu",False,11)

zambak = (1,4,6757,546)

# print(type(list1))
# print(type(thistuple))

# print(list1[0])
# print(thistuple[3])

# print(len(thistuple))
# print(len(list1))

# list1.reverse()
# thistuple.reverse() kabul etmiyor

list1[0] = 32

list1.append(70)
# thistuple.append(81)

adet = list1.count(7)
# adet = thistuple.count(9)
print(thistuple + thistuple2)

list2 = tuple([3,4,5,6,8,9,2])

print(type(list2))
print(list2)
print(type(zambak))
print(adet)