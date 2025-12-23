# check if it is a girl or boy if girl it has to be even otherise boy

name = input("Enter the name: ")

distinct = set(name.lower())

if len(distinct) % 2 == 0:
    print("CHAT WITH HER!")
else:
    print("IGNORE HIM!")

