#Lists
#Dictionaries 
#Tupples


my_Students = ['Abdullah' , 'Malak' , 'Amna' , 'Mohammad' , 'Ali']
print(my_Students)

#access 1 value in my List 
print(my_Students[0])

my_Students[1] = 'Jamal'

print(my_Students)



#access 1 value in my List  at last
print(my_Students[-1])

my_Students.append("Yusef")

print(my_Students)



#extend() : adds multiple values to the list

my_Students.extend(['Ayah' , 'Mariam'])

print(my_Students)


my_Students.pop()

print(my_Students)


my_Students.pop(0)
print(my_Students)


#insert() add's an element to our list at an index

my_Students.insert(0 , 'Hessa')
print(my_Students)

#remove() : removes an element from the array


my_Students.remove('Ali')

print(my_Students)

my_Students.clear()

print(my_Students)

my_Students.extend(['Hessa', 'Jamal', 'Amna', 'Mohammad', 'Yusef', 'Ayah'])
print(my_Students)


for student in my_Students:
    print(f"{student} is in Software engineer")



for index,student in enumerate(my_Students):
    print(f"{index} : {student} is in Software engineer")


    print(list(enumerate(my_Students)))


    print(my_Students[0 : 2])


print(my_Students[ : 2])

print(my_Students[0 :: 2])



my_Students[2 : 2]  = ["New VALUE" , "Sayed"]

colors = ('red' , 'Blue' , 'Greem')

print (colors[1])



#Dictionaries

my_Studentss = {

    "Name" : "Abdullah",
    "favorite_language" : "Python"
}

print(my_Studentss)

print(my_Studentss['Name'])

my_Studentss['favorite_language'] = 'Javascript'
print(my_Studentss)



my_Studentss['Course'] = 'Software Engineer'
print(my_Studentss)

del my_Studentss['Course']


print(my_Students)



for key , value in my_Studentss.items() :

    print(f"{key}")




    # Exercise 1: List and Indexing


def manage_students():
    array = ["name1" , "Jamal" , "Mahdi"]
    first_Student = array[1]
    last_student = array[2]
    return first_Student + last_student
    # your code here

# Call the function and print the result
print('Exercise 1:', manage_students())






# Exercise 2: Loop and String Concatenation
#
# Create a tuple named foods containing the same number of foods (strings) as there are names in the students list.
# Create a variable named meal and assign an empty string to it.
# Use a for loop to iterate over the strings in foods and append each string to meal.

def combine_foods():
   mytuple = ("apple", "banana", "cherry")
   meal = ""
   for food in mytuple:
       meal  += f"{food}"
   return meal
# Call the function and print the result
print('Exercise 2:', combine_foods())




# Exercise 3: Slicing Tuples
#
# Using the slice operator, assign a new tuple containing only the last two food strings in the foods to a variable named last_two_foods.

def slice_foods():
      mytuple = ("apple", "banana", "cherry")
      newTuple = mytuple[1:3]
      return newTuple

# Call the function and print the result
print('Exercise 3:', slice_foods())


# Exercise 4: Dictionaries and String Formatting
#
# Create a dictionary named home_town containing the keys of city, state, and population.
# Using the home_town dictionary, assign to a variable named home_town_message a string with this format: “I was born in <city>, <state> - population of <population>”

def hometown_info():
     home_town = {

    "city" : "Riffa",
    "state" : "Southern Governance",
    "population" : "1.6"
                }
   
     home_town_message = "I was born in " + home_town["city"] + " " + home_town["state"] + "- population " + home_town['population']
     return home_town_message


# Call the function and print the result
print('Exercise 4:', hometown_info())



# Exercise 5: Iterating Over Dictionary Items
#
# Define an empty list named home_town_items.
# Use a for loop to iterate over the key: value pairs in the home_town dictionary and append a string with the following format to home_town_items: "<key> = <value>"

def list_home_town_items():
   home_town_items = []

   for index,value in enumerate(home_town_items):
    return(f"{index} : {value} ")


# Call the function and print the result
print('Exercise 5:', list_home_town_items())