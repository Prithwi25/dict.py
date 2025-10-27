# # empty dictionary
# my_dictionary = {}

# # dictionary with integer keys
# my_dictionary = {1: 'apple', 2: 'ball'}

# # dictionary with mixed keys
# my_dictionary = {'name': 'John', 1: [2, 4, 3]}

my_dictionary = {'name': 'Jack', 'age': 26, 'city': 'Dhaka'}

# Output: Jack
print(my_dictionary['name'])
print(my_dictionary.get('age'))

# update value
my_dictionary['age'] = 27
print(my_dictionary)

# add item
my_dictionary['address'] = 'Downtown'
print(my_dictionary)

# remove particular element
my_dictionary.pop('age')
print(my_dictionary)

# access a particular element
print("Address :", my_dictionary.get('address'))

# remove all the elements
my_dictionary.clear()
print(my_dictionary)
