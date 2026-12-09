# Task 1 - data from list
# length_of_list = 10
# numbers = []
# while length_of_list > 0:
#     new_number = int(input("Enter a number\n"))
#     numbers.append(new_number)
#     length_of_list -= 1
# odd = 0
# even = 0
# positive = 0
# negative = 0
# zero = 0
# for i in numbers:
#     if i > 0:
#         positive += 1
#     elif i < 0:
#         negative += 1
#     else:
#         zero += 1
#     if i % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print("Evens: " + str(even) + "\nOdds: " + str(odd) + "\nPositives: " + str(positive) + "\nNegatives: " + str(negative) + "\nZeros: " + str(zero))

# Task 2 - removing duplications from list
# nums = [1, 2, 3, 4, 5, 6, 5, 4, 5, 6, 1, 0, 1, 3]
# print(str(nums))
# new_nums = []
# skipped_nums = 0
# for i in nums:
#     if i not in new_nums:
#         new_nums.append(i)
#     else:
#         skipped_nums += 1
# nums = new_nums
# print(str(nums))
# print("Skipped numbers: " + str(skipped_nums))

# Task 3 - extend command
# list = [1, 2, 3, 4]
# print(list)
# #list.extend(5) #comment this line to remove the error from the code
# # print(list)
# list.extend("Hello there")
# print(list)
# list.extend([5, 6, "General Kenobi"])
# print(list)
# list.append([7, 8, 9])
# print(list)

# Task 4 - find integers in list
# everything_list = [2, 3, 3.14, "Bob", -2, 3, 42, True, "null", False, 0]
# integers_list = []
# for i in everything_list:
#     if type(i) == int:
#         integers_list.append(i)
# print(integers_list)

# Task 5 - largest gap in a list
# random_numbers = [12, 33, 39, 83, 75, 28, 79, 52, 34, 57, 95, 40, 73, 13, 24, 26, 93, 68, 48, 45, 10, 87, 37, 20, 85, 99, 98, 92, 81, 43,  9, 31, 91, 67, 46, 66, 25, 76,  7, 61, 15, 63, 41, 71, 19, 22, 62, 35, 90, 97, 30, 78, 60,  2, 50,  1, 42, 94, 51, 96, 69, 77, 58, 47, 53, 54, 70,  3, 84, 14, 86, 56, 89,  8,  5, 38, 44, 18, 88, 23, 65, 74, 16, 82, 64, 100, 27, 59, 29, 72, 17, 55, 49, 21, 80, 11, 36, 6, 4, 32]
# smallest = min(random_numbers)
# greatest = max(random_numbers)
# print("The smallest number is " + str(smallest) + ".")
# print("The greatest number is " + str(greatest) + ".")
# print("The smallest number is at index " + str(random_numbers.index(smallest)) + ".")
# print("The greatest number is at index " + str(random_numbers.index(greatest)) + ".")
# biggest_gap = greatest - smallest
# print("The gap between these numbers is " + str(biggest_gap) + ".")

# Task 6 - largest and second largest numbers
# my_list = [2, 7, 3, 1, 9, 4]
# print(my_list)
# index = 0
# largest_number = my_list[0]
# while index < len(my_list):
#     if largest_number < my_list[index]:
#         largest_number = my_list[index]
#         largest_index = index
#     index += 1
# # print(largest_index)
# second_largest_number = my_list[0]
# index = 0
# while index < len(my_list):
#     if largest_number != my_list[index] and second_largest_number < my_list[index]:
#         second_largest_number = my_list[index]
#     index += 1
# diff = largest_number - second_largest_number
# largest_number -= diff
# my_list[largest_index] = largest_number
# my_list.insert(largest_index+1, diff)
# print(my_list)
# print("The largest number was " + str(largest_number+diff) + ". The second largest was " + str(second_largest_number) + ".")

# Task 7 - sorting a list (sin usar sort)
# list_to_sort = [41, 4, 13, 43, 30, 22, 11,  5, 38, 92, 36, 33, 35, 26, 85, 95, 68, 56, 62, 55, 75, 73, 42, 88, 54, 64, 78]
# print(list_to_sort)
# sorted = False
# while not sorted:
#     i = 0
#     sorted = True
#     while i < len(list_to_sort)-1:
#         if list_to_sort[i] > list_to_sort[i+1]:
#             temp = list_to_sort[i]
#             list_to_sort[i] = list_to_sort[i+1]
#             list_to_sort[i+1] = temp
#             sorted = False
#         i += 1
# print(list_to_sort)

# ------------------------------------------- #

#Task 1 - find all the common values in the two lists
# list_1 = [61, 5, 6, 28, 87, 52, 89, 51, 86, 29, 93, 26, 99, 16, 36, 53, 47, 95, 18, 54, 62, 37, 34, 11, 75, 90, 88, 24, 72, 76, 55, 44,  3, 50, 35, 17, 94,  7, 31,100, 42, 43, 74, 83, 82,  4, 10]
# list_2 = [5, 9, 62, 79, 17, 68, 54, 50, 60, 89, 29, 41, 83, 77,  3, 86, 56, 13, 26, 52, 98, 81, 82, 74, 55, 66, 92, 61, 30, 37, 57, 91,  2, 71, 93, 35, 33, 24,100, 19, 65, 95, 90, 38, 88, 31, 80, 70, 25, 39, 15, 85, 42, 94, 11, 76, 32,  7, 48]
# common_values = []
# for i in list_1:
#     for j in list_2:
#         if i == j:
#             common_values.append(i)
# print(common_values)

#Task 2 - create one number from the list values
# numbers = [12, 54, 812]
# whole_number = ""
# for i in numbers:
#     whole_number += str(i)
# whole_number = int(whole_number)
# print(whole_number)
# print(type(whole_number))

# Task 3 - make two lists the same
# list_1 = [43, 70, 25, 39, 15, 85, 42, 94, 11, 76, 20,  36, 48]
# list_2 = [ 36, 44, 20, 96, 69, 15, 27, 14, 87, 67, 97, 43,  8, 22]
# print(list_1)
# print(list_2)
# for i in list_1:
#     if i not in list_2:
#         list_2.append(i)
# for i in list_2:
#     if i not in list_1:
#         list_1.append(i)
# list_1.sort()
# list_2.sort()
# print(list_1)
# print(list_2)

# Task 4 - is the list sorted / is the list strictly increasing
# list = [43, 70, 25, 39, 15, 85, 42, 94, 11, 76, 20,  36, 48]
# # list.sort()
# print(list)
# sorted = True
# index = 0
# while sorted and index < len(list)-1:
#     if list[index] > list[index+1]:
#         sorted = False
#     else:
#         index += 1
# if sorted:
#     print("The list is sorted.")
# else:
#     print("The list is not sorted.")

# Task 5 - price of items in a shop
# items = ["apple", "book", "bread", "cheese", "chicken", "curry sauce", "doughnut", "toilet roll", "socks", "toothpaste"]
# prices = [1500, 1000, 700, 1600, 1900, 600, 800, 999, 500, 550]
# to_buy = []
# for i in range(len(prices)):
#     if prices[i] < 1000:
#         to_buy.append(items[i])
# print(to_buy)

# Task 6 - 100. Fibonacci number
# series = [0, 1]
# for i in range(98):
#     series.append(series[-2]+series[-1])
# print(str(series))
# print(series[-1])

# Task 7 - 400m running results
# names = ["Bob", "Wanda", "Jared", "Emma", "Lisa", "Fred", "George", "Noah", "Rachel"]
# times = [123.42, 67.15, 80.70, 118.40, 99.95, 68.22, 71.51, 102.68, 80.88]
# for i in range(len(times)):
#     for j in range(len(times)-1):
#         if times[j] > times[j+1]:
#             times[j], times[j+1] = times[j+1], times[j]
#             names[j], names[j + 1] = names[j + 1], names[j]
# print(names)
# print(times)

# Task 8 - price of the translation
# string = """Mr. and Mrs. Dursley, of number four, Privet Drive, were proud to say that they were perfectly
# normal, thank you very much. They were the last people you’d expect to be involved in anything
# strange or mysterious, because they just didn’t hold with such nonsense.
#  Mr. Dursley was the director of a firm called Grunnings, which made drills. He was a big, beefy
# man with hardly any neck, although he did have a very large mustache. Mrs. Dursley was thin
# and blonde and had nearly twice the usual amount of neck, which came in very useful as she
# spent so much of her time craning over garden fences, spying on the neighbors. The Dursleys
# had a small son called Dudley and in their opinion there was no finer boy anywhere.
#  The Dursleys had everything they wanted, but they also had a secret, and their greatest fear was
# that somebody would discover it. They didn’t think they could bear it if anyone found out about
# the Potters. Mrs. Potter was Mrs. Dursley’s sister, but they hadn’t met for several years; in fact,
# Mrs. Dursley pretended she didn’t have a sister, because her sister and her good-for-nothing
# husband were as unDursleyish as it was possible to be. The Dursleys shuddered to think what the
# neighbors would say if the Potters arrived in the street. The Dursleys knew that the Potters had a
# small son, too, but they had never even seen him. This boy was another good reason for keeping
# the Potters away; they didn’t want Dudley mixing with a child like that.
#  When Mr. and Mrs. Dursley woke up on the dull, gray Tuesday our story starts, there was
# nothing about the cloudy sky outside to suggest that strange and mysterious things would soon be
# happening all over the country. Mr. Dursley hummed as he picked out his most boring tie for
# work, and Mrs. Dursley gossiped away happily as she wrestled a screaming Dudley into his high
# chair.
#  None of them noticed a large, tawny owl flutter past the window.
#  At half past eight, Mr. Dursley picked up his briefcase, pecked Mrs. Dursley on the cheek, and
# tried to kiss Dudley good-bye but missed, because Dudley was now having a tantrum and
# throwing his cereal at the walls. """
# price_1 = 2 * len(string)
# print(price_1)
# words = 1
# for i in string:
#     if i == " ":
#         words += 1
# price_2 = 12 * words
# print(price_2)

# Task 9 - getting information from a person
# name = ["Bob", "Wanda", "Jared", "Emma", "Lisa", "Fred", "George", "Noah", "Rachel"]
# age = [26, 31, 35, 41, 58, 30, 46, 61, 25]
# gender = ["male", "female", "male", "female", "female", "male", "male", "male", "female"]
# job = ["web developer", "marketing director", "content creator", "human resources", "CEO", "software developer", "public relations manager", "tester", "sales representative"]
# salary = [1500, 1500, 1400, 1300, 1400, 1500, 1400, 1300, 1500]
# i = 0
# for i in range(len(name)-1):
#     for j in range(i+1, len(name)):
#         if name[i] > name[j]:
#             name[i], name[j] = name[j], name[i]
#             age[i], age[j] = age[j], age[i]
#             gender[i], gender[j] = gender[j], gender[i]
#             job[i], job[j] = job[j], job[i]
#             salary[i], salary[j] = salary[j], salary[i]
# print(name)
# print(age)
# print(gender)
# print(job)
# print(salary)
