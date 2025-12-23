# hash table
number_of_petal = {
    "Euphoria" : 2,
    "Trillium" : 3,
    "Columbine" : 5,
}

value_hash1 = hash("Euphoria")  # returns an integer hash value
print(value_hash1)
value_hash2 = hash("Trillium")  # returns an integer hash value
print(value_hash2)                  
value_hash3 = hash("Columbine")  # returns an integer hash value
print(value_hash3)

#test 
print("")
print(value_hash1 % 5)
print(value_hash2 % 5)
print(value_hash3 % 5)
print("")