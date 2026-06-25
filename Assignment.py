#1. You have a list containing mixed data types represented as strings. Write a Python program
# using a filter() and lambda function to keep only the alphabetic items letters only and
# remove any numeric strings from the list." 
items = ['sql', '123', 'python']
n=list(filter(lambda x:x.isalpha(),items))
print(n)
#2. You are managing an e-commerce inventory database. Given a list of product dictionaries,
# write a Python program using a filter() and lambda function to extract and display only the
# products that are currently in stock (instock: True) products = [ {'id': 1, 'name': 'laptop',
# 'category': 'electronics', 'price': 1200, 'instock': True}, {'id': 2, 'name': 'smartphone',
# 'category': 'electronics', 'price': 800, 'instock': False} ]
products = [ {'id': 1, 'name': 'laptop',
'category': 'electronics', 'price': 1200, 'instock': True}, {'id': 2, 'name': 'smartphone',
'category': 'electronics', 'price': 800, 'instock': False} ]
stock=list(filter(lambda x:x['instock']==True,products))
for i in stock:
    print(i['name'])
#3. Create a simple calculator program using Python functions.
# Create four separate functions: add(), subtract(), multiply(), and divide() Each function
# should take two numbers as parameters and return the result Create a main calculator()
# function that:
#  Displays a menu with options (Add, Subtract, Multiply, Divide, Exit)
#  Takes user input to select an operation
#  Gets two numbers from the user
#  Calls the appropriate function based on user choice
#  Displays the result
#  Continues until the user chooses to exit
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def calculator():
    while True:
        print("Menu:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Select an operation (1-5): ")

        if choice == '5':
            print("Exiting the calculator. Goodbye!")
            break

        if choice in ['1', '2', '3', '4']:
                
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
        else:
                print("Invalid input. Please enter numbers only.")
                continue
        if choice == '1':
                result = add(num1, num2)
        elif choice == '2':
                result = subtract(num1, num2)
        elif choice == '3':
                result = multiply(num1, num2)
        elif choice == '4':
                result = divide(num1, num2)

        print(f"Result: {result}")
    else:
        print("Invalid choice. Please select a valid operation.")

calculator()
#4. Create a function, remove_at_idx, with the following features:
#  Takes a list as its first argument.
#  Takes a positive index as its second argument.
#  Removes the element at the given index and decreases the index of all subsequent
# elements by one
#  Returns a new list
def remove_at_idx(lst, idx):
    if idx < 0 or idx >= len(lst):
         print("Index out of range.")
    else:
         lst.pop(idx)
    return lst
print(remove_at_idx([1, 2, 3, 4, 5], 2))


#5. Define a function which can generate a list where the values are square of numbers between
# 1 and 20 (both included). Then the function needs to print the first 5 elements in the list
def print_squares():
    squares = [x**2 for x in range(1, 21)]
    print(squares[:5])
print_squares()
#6.Given a list of course dictionaries, write a Python program using a lambda function to filter
# and display only those courses that belong to the 'history' genre. course = [ {'title': 'Ancient
# Civilizations', 'genre': 'history'}, {'title': 'Corporate Finance', 'genre': 'commerce'}, {'title':
# 'Modern World History', 'genre': 'history'} ]
course = [ {'title': 'AncientCivilizations', 'genre': 'history'}, {'title': 'Corporate Finance', 'genre': 'commerce'}, {'title':
'Modern World History', 'genre': 'history'} ]
history_courses = list(filter(lambda course: course['genre'] == 'history', course))
for i in history_courses:
    print(i['title'])
#7.You have a list of blacklisted domains. Write a Python program using a lambda function to
# filter a list of emails and return only the ones that are considered spam those that match any
# domain in the blacklist.
# emails = ['ram.sharma@gmail.com', 'spam@hooya.com', 'virus@malware.net',
# ‘shyam.kumar@workcorp.com’]
# blacklist = ('@hooya.com', '@malware.net')
emails = [
    'ram.sharma@gmail.com',
    'spam@hooya.com',
    'virus@malware.net',
    'shyam.kumar@workcorp.com']
blacklist = ('@hooya.com', '@malware.net')
spam = list(filter(lambda email: any(email.endswith(domain) for domain in blacklist), emails))
print("Spam emails:  ", spam)
#8. Applying a 20% discount to all items in a shopping cart: price = [100, 50, 200, 75] implement
# using lambda function
price = [100, 50, 200, 75]
discounted_price = list(map(lambda x: x - (x *4 0.2), price))
print("Original prices: ", price)
print("Discounted prices: ", discounted_price)