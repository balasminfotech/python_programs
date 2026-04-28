############ Calculator program ############
# class Calculator:
#     def __init__(self,choice, num1, num2):
#         self.choice = choice
#         self.num1 = num1
#         self.num2 = num2

#     def calculation(self):        
#         if self.choice ==1:
#             result = self.num1 + self.num2
#         elif self.choice ==2:
#             result = self.num1 - self.num2
#         elif self.choice ==3:
#             result = self.num1 * self.num2
#         elif self.choice ==4:
#             result = self.num1 / self.num2
#         return result

# print("Welcome to the calculator Application")
# print("1. Enter 1 for Addition")
# print("2.Enter 2 for Subtraction")
# print("3.Enter 3 for Multiplication")
# print("4.Enter 4 for Division")
# print("5.Enter 5 for Exit an App")

# while True:
#     choice = int(input("Enter the choice: "))
#     print(f"Your selected choice is {choice}")

#     if choice in [1,2,3,4]:
#         num1 = int(input("Enter first number: "))
#         num2 = int(input("Enter second number: "))
#         calc = Calculator(choice, num1, num2)
#         result = calc.calculation()
#         print(result)
#     elif choice ==5:
#         print("You exited from the calculator App")
#         break



############ Dice program ############
# import random
# class Dice:
#     def diceRoll(self):
#         return random.randint(1,9)
# dice = Dice()
# while True:
#     choice = str(input("Enter the chioce y/n : ")).lower()
#     print(f"You  selected choice is {choice}")
#     if 'y' in choice:
#         dice_result = dice.diceRoll()
#         print('Dice roll number is : ',dice_result)
#     elif 'n' in choice:
#          print(f"You  selected choice is {choice}")
#          break
#     else:
#         print(f"You  exited  the dice Game")
#         break

############ Count the List  program ############
# num_list = [1,2,3,4,5]
# final_count = 0
# for i in num_list:
#     final_count += i
# print(f"Final list count is :{final_count}")


############ Factorial program ############
# num = 5
# factorial = 1
# for i in range(1, num +1):
#     factorial *= i
# print(f"Factorial of {num} is :{factorial}")



############ Fibonacci series program ############
# fibonaci = 10
# a = 0
# b = 1
# for i in range(fibonaci):
#     print(a, end=" ")
#     sum_a_plus_b = a + b
#     a = b
#     b = sum_a_plus_b


############ Prime Number or Not  program ############
# n = int(input("Enter a number to check Prime or Not: "))
# flag = 0
# for i in range(2, n):
#     if n % i == 0:
#         flag = 1
#         break

# if flag == 0:
#     print(f"{n} is a Prime Number")
# else:
#     print(f"{n} is Not a Prime Number")


############ Reverse a  given number from an order program ############
# n = int(input("Enter a number to print it from reverse order: "))
# while n >=0:
#     print(n, end =" ")
#     n -= 1

############ Check the string is a Palindrome or Not program ############
# str = str(input("Enter a string to check palindrome or not: "))
# if str == str[::-1]:
#     print(f"Entered string {str}  is a Palindrome")
# else:
#     print(f"Entered string {str}  is Not a Palindrome")


############ Count the vowels in a string program ############
# str = str(input("Enter a string to count the vowels: ")).lower()
# vowels_count = 0
# vowels = "aeiou"
# for i in str:
#     if i in vowels:
#         vowels_count += 1
# print(f"Vowels count from the Entered string is :{vowels_count}  ")


# ############ Check Maximum value from the List program ############
# num_list = [5,10,15,20,30,35,2]
# max_num = num_list[0]
# for i in range(0, len(num_list)):
#     if num_list[i] > max_num:
#         max_num = num_list[i]
# print(f"Maximum value from the List  is :{max_num}  ")


############ Check Minimum value from the List program ############
# num_list = [5,10,15,20,30,35,2]
# min_num = num_list[0]
# for i in range(0, len(num_list)):
#     if num_list[i] < min_num:
#         min_num = num_list[i]
# print(f"Minimum value from the List  is :{min_num}  ")


############ Random Number Guessing Game program ############
# import random
# def numberGuess():
#     random_number = random.randint(1,9)
#     return random_number
# print("Welocme to number guessing Game !!!")
# chances = 0
# while True:
#     choice = str(input("Enter your choice by typing y/n :")).lower()
#     if choice == 'y':
#         random_answer = numberGuess()
#         while True:
#             chances += 1
#             user_input = int(input("Enter the number you think between 1 and 9 :"))
#             if user_input > 9 or user_input < 0:
#                 print("try agin by selecting number between 1 and 9")
#             else:
#                 if user_input == random_answer:
#                     print(f"You have Guessed the number {random_answer} from a {chances} chances")
#                     chances = 0
#                     break
#                 elif user_input > random_answer:
#                      print(f"You guessed answer is higher")
#                 elif user_input < random_answer:
#                      print(f"You guessed answer is lower")
#     elif choice == 'n':
#         print("Your exited from the Number Guessing Game")
#         break
#     else:
#         print("Your have entered a invalid choice, please try again")



############ Password Generate program ############
# import random
# lower_char = 'abcdefghijklmnopqrstuvwxyz'
# upper_char = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# numeric_chars = '1234567890'
# special_chars = '~!@#$%^&*()_+">[}{]|=<'
# password_length = 16
# password_combination = lower_char + upper_char +numeric_chars + special_chars
# final_password = ''.join(random.sample(password_combination, password_length))
# print(final_password)

# import string
# def passwordChecker(user_entered_password):
#     lowercase_count = uppercase_count = specialchar_count = numeric_count  = 0
#     for char in list(user_entered_password):
#         if char in string.ascii_lowercase:
#             lowercase_count +=1
#         elif char in string.ascii_uppercase:
#             uppercase_count +=1
#         elif char in string.digits:
#             numeric_count +=1
#         else:
#             specialchar_count +=1

#         strength = 0
#         remarks = ''
#         if lowercase_count > 1:
#             strength += 1
#         if uppercase_count > 1:
#             strength += 1
#         if numeric_count > 1:
#             strength += 1
#         if specialchar_count > 1:
#             strength += 1

#         if strength == 1:
#             remarks = "That's a very bad password. Change it as soon as possible."
#         elif strength == 2:
#             remarks = "That's not a good password. You should consider making a tougher password."
#         elif strength == 3:
#             remarks = "Your password is okay, but it can be improved a lot"
#         elif strength == 4:
#             remarks = 'Your password is Strong'

#         print("Your password has:-")
#         print(f"{lowercase_count} lowercase letters")
#         print(f"{uppercase_count} uppercase letters")
#         print(f"{numeric_count} digits")
#         print(f"{specialchar_count} special characters")
#         print(f"Password score: {strength}/4")
#         print(f"Remarks: {remarks}")

# print("Welcome to password Generator and checker")
# while True:
#     choice = str(input("Do you want to check password strength type y/n :")).lower()
#     if choice == 'y':
#         user_entered_password = str(input("Genereate your password:"))
#         passwordChecker(user_entered_password)
#         break
#     elif choice == 'n':
#         print("Yor are Exiting the Password generator application")
#         break
#     else:
#         print("Please try again")/



############ Delete a string from a list program ############
# str_list = ['python', 'is' ,'easy', 'to', 'learn']
# remove_str = 'easy'
# new_list = []
# for i in str_list:
#     if i == remove_str:
#         del i
#         continue
#     new_list.append(i)
# print(new_list)


############ User Management usinh dictionary without storing from database program ############
# database = {'entries': []}
# SRNO = 'srno'
# NAME = 'name'
# AGE = 'age'
# GENDER = 'gender'
# OCCUPATION = 'occupation'

# def get_entry_details():
#     output = {}
#     output[NAME] = input('Enter Name: ')
#     output[AGE] = input('Enter Age: ')
#     output[GENDER] = input('Enter Gender: ')
#     output[OCCUPATION] = input('Enter Occupation: ')
#     return output

# def get_serial_no(entry):
#     return len(database['entries']) + 1

# def add_entry(entry):
#     output = {}
#     output[SRNO] = get_serial_no()
#     output[NAME] = entry[NAME]
#     output[AGE] = entry[AGE]
#     output[GENDER] = entry[GENDER]
#     output[OCCUPATION] = entry[OCCUPATION]
#     database['entries'].append(output)

# def display_entry(entry):
#     print("SRNO": entry[SRNO])
#     print("NAME": entry[NAME])
#     print("AGE": entry[AGE])
#     print("GENDER": entry[GENDER])
#     print("OCCUPATION": entry[OCCUPATION])
    
# def display_all_entries():
#     for entry in database['entries']:
#         display_entry(entry)

# print("===== Welcome To User Management System =====")
# while True:
#     print("\nWhat would you like to do:-")
#     print("1. Add an entry")
#     print("2. Update an entry")
#     print("3. Delete an entry")
#     print("4. Search an entry")
#     print("5. Display all entries")
#     print("6. Exit")
#     choice = int(input("Enter your choice:"))
#     if choice > 7 or choice < 1:
#         print("Invalid input...please try again")
#     else:
#         if choice == 1:
#             print("Enter details for the new entry:-")
#             entry = get_entry_details()
#             add_entry(entry)
#             print("User details created successfully")
#         elif choice == 2:
#             # value = select_entry_and_value()
#             print('Enter the details of the updated entry:-')
#             entry = get_entry_details()
#             # update_entry(value, entry)
#             print("Entry successfully updated...")
#         elif choice ==5:
#             display_all_entries()
#         elif choice == 6:
#             print('Exiting')
#             break


############ Capitalize First and Last letter from a string program ############
# def capitalize_first_last_letters(str1):
#     str_data = str1.title()
#     result = ''
#     for char_data in str_data.split():
#      result += char_data[:-1] + char_data[-1].upper()+ " "
    
# final_result = capitalize_first_last_letters("python language is very easy")
# print(final_result)

############ First character and Last character from a string program ############
# str_data = 'PythonProgramming'
# str_capitalize = str_data.title() 
# final_string = str_capitalize[:-1] + str_capitalize[-1]
# print(final_string)


############ Check element present in a list program ############
# list_of_num = [1,2,3,4,5,6,7]
# find_element = [5,7]
# for list_data in list_of_num:
#     if list_data in find_element:
#         print(f"Element {list_data} present from the list")

############ Check any special character exist in a string program ############
# Way-> 1:
#############
# def check_special_char(char):
#     for str_data in char: 
#         if not str_data.isalnum():
#             return True
#     return False
# # result = check_special_char('hello@123$')
# result = check_special_char('hello')
# print(result)

# Way-> 2:
#############
# import re
# def any_special_char(s):
#     return bool(re.search(r'[^a-zA-Z0-9]', s))
# result = any_special_char('hello@')
# print(result)


############ count number of uppercase, lowercase, numbers, special chars from a string program ############
# def char_count(str_data):
#     lower = upper = numeric = sp = 0
#     for char in str_data:
#         if char.isupper():
#             upper += 1
#         elif char.islower():
#             lower += 1
#         elif char.isdigit():
#             numeric += 1
#         else:
#             sp += 1
#     return lower, upper, numeric, sp

# up, low, num, sp = char_count('HelloWorld@123#')
# print('Uppercase Letter count', up)
# print('Lowercase Letter count', low)
# print('Numeric count', num)
# print('Special character count', sp)


# ############ Count the number of times a values appeared from the list program ############
# list_data = [1,2,2,3,3,3,4,4,4,5,]
# dict_values_count = {}
# for item in list_data:
#     if item not in dict_values_count:
#         dict_values_count[item] = 1
#     else:
#         dict_values_count[item] += 1
# print('No of times the values apperared from a list: ', dict_values_count)


# ############ Count the number of times a string appeared from the list program ############
# list_data = ['one','two','two','three','three','three','four','four','four','five']
# dict_values_count = {}
# for item in list_data:
#     if item not in dict_values_count:
#         dict_values_count[item] = 1
#     else:
#         dict_values_count[item] += 1
# print('No of times the values apperared from a list: ', dict_values_count)


############ Clear the list program ############
# list_data = [1,2,3,4,5]
# list_data = []
# list_data.clear()
# del list_data[:]
# print(list_data)

############ Count how many vowels present in the string program ############
# way-1:
#-------
# vowel_str = "Welcome to hello world"
# vowels = 'aeiou'
# vowels_count = 0
# for vowel in vowel_str.lower():
#     if vowel in vowels.lower():
#         vowels_count += 1
# print("No of vowels present in the string are:{} ".format(vowels_count))

# way-2:
#-------
# vowel_str = "Welcome to hello world"
# vowels = 'aeiou'
# vowels_count = {}
# for vowel in vowel_str.lower():
#     if vowel in vowels.lower():
#         if vowel not in vowels_count:
#             vowels_count[vowel] = 1
#         else:
#             vowels_count[vowel] += 1

# print("No of vowels present in the string are:{} ".format(vowels_count))


############ Copy the list values program ############
# list_data = [1,2,3,4,5,6,7]
# list_slice = list_data[:]
# list_create = list(list_data)
# new_lst = []
# new_lst.extend(list_data)
# copied_list = list_data.copy()
# print(list_slice)
# print(list_create)
# print(copied_list)
# print(new_lst)
# print(list_data)

############ Count the length of the list program ############
# way -> 1
# -----------
# list_values = [9,8,7,6,5,4,3,2,1]
# list_length = len(list_values)
# print(list_length)

# way -> 2
# -----------
# list_count = 0
# for list_cnt in list_values:
#     list_count += 1
# print(list_count)


############ Multiplication of all the numbers from a list program ############
# list_values =[1,2,3,4,5,6,7,8,9]
# multiply_result = 1
# for list_data in list_values:
#     multiply_result *= list_data
# print("Final multiplication of all the numbers from a list are {} ".format(multiply_result))


############ Replace a char from a string program ############
# str_data = "Welcome to python programming.com"
# replaced_string = str_data.replace(".", ' ')
# print(replaced_string)

############ Get the portion of the string program ############
# string_data = "welocmetopythonprgorams"
# # print(string_data[:])
# # print(string_data[1:5])
# # print(string_data[:15])
# print(string_data[11:])
# print(string_data[11::2])
# # print(string_data[::4])
# # print(string_data[::-1])
# # print(string_data[:-5:-1])


############ Reverse a  given list from an order program ############
list_values = [6,9,3,2,1]
# list_values.sort()
# list_values.sort(reverse=True)
# print(list_values)
# print(sorted(list_values))
# print(sorted(list_values, key=lambda x:x))
# print(sorted(list_values, reverse=True))


############ sort the list  in ascending without built-in function program ############
# def sort_list_asc(num_list):
#     num_length = len(num_list)
#     for i in range(num_length):
#         for j in range(0, num_length-i-1):
#             if num_list[j] > num_list[j+1]:
#                 num_list[j] , num_list[j+1] = num_list[j+1], num_list[j]
#     return num_list
# num_list = [5,10,15,20,30,35,2]
# sorted_num_list = sort_list_asc(num_list)
# print(f"sorted value from the List  is :{sorted_num_list}  ")

############ String to list program ############
# str_data = "Welcome to python programming"
# split_str = str_data.split()
# print(split_str)


############ list to string program ############
# list_data = ['Welcome', 'to', 'python', 'programming']
# joined_str = ' '.join(list_data)
# print(joined_str)


############ Swap first and last number from a list program ############
# swap_list = [9,5,4,3,2,1]
# list_length = len(swap_list)
# swap_list.sort()
# print("After Sorted", swap_list)
# swap_last = swap_list[-1]
# swap_first = swap_list[0]
# extract_middle = swap_list[1:5]
# print("Extracted_middle", extract_middle)
# new_list = []
# new_list.append(swap_last)
# new_list.extend(extract_middle)
# new_list.append(swap_first)
# print("After swapped ", new_list)


############ Find the largest and smallest number from a list program ############
# list_values = [9,4,3,8,7,5,1,2,6]
# list_values.sort()
# print("Smallest values from the list is : {}".format(list_values[0]))
# print("First largest values from the list is : {}".format(list_values[-1]))
# print("Second largest values from the list is : {}".format(list_values[-2]))

############ Find the substring present in a string  program ############
# str_data="Welcome to python programming"
# sub_str='python'
# if sub_str in str_data.lower():
#     print(f"Substring {sub_str} is present{sub_str}")
# else:
#     print(f"Substring {sub_str} does not present")


############ Find the string and numeric present in a string  program ############
# str_data ="1234data467plan"
# str_values = ''
# numeric_values = ''
# for iter_data in str_data:
#     if iter_data.isdigit():
#         numeric_values = numeric_values + str(iter_data)
#     if iter_data.isalpha():
#         str_values = str_values+ str(iter_data)
# print(f"Final numeric values from a string are :{numeric_values}")
# print(f"Final string values from a string are :{str_values}")


############ Get the file path  program ############
import os
# os_path = os.path
# print("Display directory as well as current file name: ", os_path.abspath(__file__))
# print("Display only Full directory path :", os_path.dirname(__file__))
# print("Display filename only: ", os_path.basename(__file__))

############ Check the file or directory exist, get filesize  program ############
# import os
# os_path = os.path
# print('Check file Exist or Not', os_path.exists('testing.py'))
# print("Check It Is a file:", os_path.isfile("testing.py"))
# print("Check It Is a directory:", os_path.isdir("..\Python"))
# print("get file Size:", os_path.getsize("testing.py"), "bytes")

# path = "d:/Python/testing.py"
# print("split path directory and file name" ,os_path.split(path))
# print("split file name  and file extension:", os.path.splitext("testing.py"))
# print("Get current working directory", os.getcwd())


############  List all the files create/remove directory, remove files, get filesize  program ############
import os
# os.mkdir("demo")
# os.rmdir("demo")
# files = os.listdir('.')
# print(files)
# os.remove('test.txt')

############  Get list of files with file extension ############
# from pathlib import Path
# files = list(Path(".").glob("*.py"))
# print(files)

############  Get only files  ############
# import os
# path = "."
# files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
# print(files)


############  Get only directories  ############
# import os
# folders = [f for f in os.listdir(".") if os.path.isdir(f)]
# print(folders)



############ File mode and its Meaning ############
# | Mode  | Meaning                     |
# | ----- | --------------------------  |
# | "w" | Write (overwrite/create)      |
# | "a" | Append (add/create)           |
# | "x" | Create only (error if exists) |
# | "r" | Read (file must exist)        |


############  create a file if it does not exist and close it program ############
# f= open("demo.txt", 'w')
# f.close()


############ create a file and overwrite its content and closes it program ############
# with open("demo.txt", 'w') as f:
#     f.write("Welcome to python programming")
#     f.close()


############ Create File Only If Not Exists ("x" mode)| throws an error if same file already exist program ############
# with open("demo.txt", 'x') as f:
#     f.write("Welcome to python programming")
#     f.close()


############ Creates file if not exists| Adds content to end ############
# with open("demo.txt", "a") as f:
#     f.write("\nAppended line")


############ Read file content| file must be exists ############
# with open("d:/Python/demo.txt", "r") as f:
    # content = f.read()
    # print("Read entire content :",content)
    # for line in f:
    #     print("Read the file content line by line: ",line, end="")
    # content = f.readlines()
    # print("Read entire content as a list :",content)
    # print("Read one line at a time :", f.readline())
    # print("Read one line at a time :", f.readline())

############ Read file content Modern approach recommended ############
# from pathlib import Path
# file_content = Path("demo.txt").read_text()
# print(file_content)


############ sys module  ############
# import sys
# print("Name of the script", sys.argv[0])
# print("Number of the arguments", len(sys.argv))
# print("Argument List", str(sys.argv))


############ BMI Calucator  ############
# weight = int(input("Enter you weight: "))
# height = int(input("Enter you height: "))
# bmi = weight / (height * height)
# print(f"Your BMI is: {bmi}")


############ Date subtraction   ############
# from datetime import date
# present_date = date(2026, 4, 27)
# past_date = date(1990, 4, 4)
# date_diff = present_date - past_date 
# print("Difference of date is : ", date_diff)
# days = date_diff.days
# months = date_diff / 30
# years = date_diff / 365
# print("Days: ", days)
# print("Months", months)
# print("Years: ", years)


############ Dispaly calender for the month of specific year   ############
# import calendar
# month = int(input("Enter month: "))
# year = int(input("Enter year: "))
# print(calendar.month(year, month))


############ Check the list and set type ############
# list_data = [1, 2, 3, 4, 5]
# set_data = {1, 2, 3, 4, 5}
# if type(list_data) == list:
#     print("this data is a list type")
# if type(set_data) == set:
#     print("this data is a set type")


############ Check the number is a positive, negative or zero ############
# num = int(input("Enter a Number: "))
# if num > 0:
#     print(f"Entered number {num} is positive integer")
# elif num ==0:
#     print("Entered number is azero")
# else:
#     print(f"Entered number {num} is negative integer")


############ Check the string is present at starting  ############
# def check_string(str_data):
#     if len(str_data)>= 2 and str_data[:2]== "Is":
#         return str_data
#     return "Is"+str_data
# string_check_result = check_string("bIsstr")
# print(string_check_result)


############ Clear the string from the termial   ############
# import os,time
# print(os.system('cls'))
# time.sleep(2)

############ Concatenante the list values ############
# def concatenante_data(lst):
#     concat = ''
#     for item_data in lst:
#         concat += str(item_data)
#     return concat
# list_data = [1, 2, 3, 4, 5, 6]
# final_result = concatenante_data(list_data)
# print(final_result)

# val=["red","white","black"]
# result=''
# for i in val:
#     result +="-"+i
# print(result[1:])

############ Convert the list values into a string ############
# list_data = ['red', 'green', 'blue', 'yellow']
# joined_str = ' '.join(list_data)
# print("All colors are: ", joined_str)


############ Extract the number and string from a text ############
# str_data = "Helo1234world"
# num_values = []
# str_values = ''
# for item in str_data:
#     if item.isnumeric():
#         num_values.append(item)

#     else:
#         str_values += item
# print(f"Final string values are {str_values}")
# print(f"Final numeric values are {''.join(num_values)}")

# | Code | Meaning   |
# | ---- | --------- |
# | `%d` | Day       |
# | `%m` | Month     |
# | `%Y` | Year      |
# | `%H` | Hour (24) |
# | `%M` | Minute    |
# | `%S` | Second    |

############ Python get Date Time  ############
# from datetime import datetime, date
# today_date = datetime.now()
# print(today_date)
# print("Current Year:", today_date.strftime("%Y"))
# print("Current Month:", today_date.strftime("%m"))
# print("Current date:", today_date.strftime("%d"))
# print("Hours :", today_date.strftime("%H"))
# print("Minutes :", today_date.strftime("%M"))
# print("seconds :", today_date.strftime("%S"))
# print("Get days of a week",today_date.strftime("%A"))
# from datetime import date
# print("today_date", date.today())


############ Python format the Date ############
# from datetime import datetime
# todays_date = datetime.now()
# print("Current Date is: ", todays_date.strftime("%Y-%m-%d %H:%M:%S"))


############ Convert string format to the Date format ############
# from datetime import datetime
# date_str = "28-04-2026"
# datefromat = datetime.strptime(date_str, "%d-%m-%Y")
# print("converted string to date format is: ", datefromat)


############ Add days to the Date  ############
# from datetime import datetime, timedelta
# today_days = datetime.now()
# added_days = today_days + timedelta(days=7)
# print("current date with adding 7 days: ", added_days)


############ Get the difference between two dates############
# from datetime import datetime
# date_1 = datetime(2026, 4, 28)
# date_2 = datetime(1990, 4, 5)
# date_difference = date_1 - date_2
# print(f"Difference between two date are: {date_difference} days")


############ Convert the date into timestamp ############
# from datetime import datetime
# timestamp = datetime.now().timestamp()
# print(timestamp)

############ Get the date from the timiestamp ############
# from datetime import datetime
# ts = 1777353608.045052
# dt = datetime.fromtimestamp(ts)
# print(dt)


############ Get the last day of the month ############
# import calendar
# year = 2026
# month = 4
# last_day = calendar.monthrange(year, month)[1]
# print(last_day)


############ Simple CountDown Timer ############
# import time
# for i in range(10, 0, -1):
#     print(i)
#     time.sleep(2)
# print("done")


############ No of decimals ############
# str_num = "11236912683"
# num = float(str_num)
# print(f"{num:.2f}")
# print(f"{num:.3f}")


########### Decimal after first 2 digits ############
# str_num = "11236912683"
# first_2_decimal = str_num[:2] + "." + str_num[2:]  if len(str_num) >=2 else str_num
# print(first_2_decimal)

########### DGet the number divisible by 5 in one list | and rest of the number in another list ############
# num = [5,10,2,15,20,6,7,9,30]
# divisible_by_5 = []
# other_numbers = []
# for item in num:
#     if item % 5 == 0:
#         divisible_by_5.append(item)
#     else:
#         other_numbers.append(item)
# print(f"Number which is divisible by 5 are : {divisible_by_5}")
# print(f"Other numbers are: {other_numbers}")


########### Get enviromnent variables ############
# from dotenv import load_dotenv
# load_dotenv()
# print(os.getenv("SECRET_KEY"))
# import os
# Access all environment variables 
# print('*----------------------------------*')
# print("OS Enviorn: ",os.environ)
# print('*----------------------------------*')
# # Access a particular environment variable 
# print(os.environ['HOME'])
# print('*----------------------------------*')
# print("OS Path: ",os.environ['PATH'])
# print('*----------------------------------*')


########### Get dictionary items ############
# d = {'Red': 'Green'}
# print(d.items())
# (c1, c2), = d.items()
# print(c1)
# print(c2)


########### Get File or Directory exist ############
# import os
# file_path = "D:/Python/demo.txt"
# if os.path.isfile(path=file_path):
#     print(f"File exist in the directory: {file_path}")

# directory_path = "D:/Python/"
# if os.path.isdir(directory_path):
#     print(f"Directory exists at the path: {directory_path}")
# else:
#     print("Directory does not exist")


########### Get the list of File in a  Directory  ############
# import os
# path = "D:/Python/"
# dir_list = os.listdir(path)
# print("List of files present in the directory: ",dir_list)
# for x in os.listdir():
#     if x.endswith(".py"):
#         # Prints only text file present in My Folder
#         print(x)
#         # print the size of a file
#         size=os.path.getsize(x)
#         print(size ,"bytes")


########### Print the * using loop ############
# for i in range(1,7):
#     for j in range(0,i):
#         print("*" ,end=" ")
#     print()


########### Split multiple input of int in a list ############
# split_result = list(map(int, input("Enter interger values: ").split()))
# print(split_result)


########### Print the matric using list ############
# rows = int(input("Enter rows: "))
# matrix = []
# for _ in range(rows):
#     row = list(map(int, input().split()))
#     matrix.append(row)
# print(matrix)
# print(f"Final matrix is :{matrix}")


########### Get hostname and Ip Address ############
# import socket
# hostname=socket.gethostname()
# print(hostname)
# ipAddr=socket.gethostbyname(hostname)
# print(ipAddr)

###########  Converts JSON string to  Python dictionary ############
# print("Converts JSON string → Python dictionary")
# import json
# json_string = '{"name": "John", "age": 30}'
# print("Json string: ", json_string, type(json_string))
# data = json.loads(json_string)
# print("Python dict:", data, type(data) )


########### Converts Python dictionary to JSON string   ############
# print("Converts Python dictionary → JSON string")
# import json
# data = {"name": "John", "age": 30}
# print(" Python dict:", data , type(data))
# json_string = json.dumps(data)
# print("Json string: ", json_string)
# print(type(json_string))

########### Enter comma seperate values   ############
# multi_input = input("enter comma seperated values: ")
# multi_split = multi_input.split(",")
# print(f"Splitted values : {multi_split}")
# tuple_data = tuple(multi_split)
# set_data = set(tuple_data)
# print(tuple_data)
# print(set_data)


########### Check thte entered number is Odd or Even Nmber   ############
# values=int(input("Enter number to find odd or even : "))
# mod=values % 2
# if mod>0:
#     print("the number {} is odd".format(values))
# else:
#      print("the number {} is even".format(values))


########### Get current working directory  ############
# from pathlib import Path
# import os
# # Get the base directory
# basedir = str(Path().cwd())
# print(basedir)


########### Get current working directory  ############
# import sys
# print("Python version: ", sys.version)
# print("Version info: ", sys.version_info)


########### Replace first characeter from a string  ############
# def change_char(str1):
#   char = str1[0]
#   str1 = str1.replace(char, '$')
#   str1 = char + str1[1:]
#   return str1
# print(change_char('restart'))


########### string  with enumerate############
# str1 = "w3resource"
# for index,char in enumerate(str1):
#     print("charcter : ", index ,"->",  char)


########### find the longest word from a list ############
# words = ["apple", "banana", "kiwi", "watermelon"]
# longest = words[0]
# for word in words:
#     if len(word) > len(longest):
#         longest = word
# print("Longest word from a list is: ", longest)
#               ( or )
# words = ["apple", "banana", "kiwi", "watermelon"]
# longest = max(words, key=len)
# print(longest)

########### Smallest word from a list ############
# words = ["apple", "banana", "kiwi", "grape"]
# smallest = words[0]
# for word in words:
#     if len(word) < len(smallest):
#         smallest = word
# print(smallest)
#               ( or )
# words = ["apple", "banana", "kiwi", "watermelon"]
# smallest = min(words, key=len)
# print(smallest)


########### count the char present in no of times in a string ############
# x="balasubramanian"
# dict={}
# for i in x:
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=+1
# print("Final dictoinary count ",dict)