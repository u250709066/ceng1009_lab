# Exercise 1
#
# def combine_lists(list1, list2):
#     combined_list = list1 + list2
#     print(combined_list)
#
# list1 = [1, 2, 3, 4]
# list2 = ["Red", "Green", "Black"]
# combine_lists(list1, list2)
#
# Exercise 2

# def find_common(list_a, list_b):
#     for item in list_a:
#         if item in list_b:
#             print(item)
#
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
# find_common(list_a, list_b)



#  Exercise 3
# def check_palindrome(lst):
#     if lst == lst[::-1]:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# check_palindrome([1, 2, 3, 2, 1])


# Exercise 4

# def second_largest(lst):
#     largest = max(lst)
#     second_max = None
#     for num in lst:
#         if num != largest:
#             if second_max is None or num > second_max:
#                 second_max = num
#     return second_max
#
# print(second_largest([10, 3, 8, 10, 2]))

# Exercise 5

# def filter_range(lst):
#     result = []
#     for num in lst:
#         if 10 <= num <= 50:
#             result.append(num)
#     return result
#
# print(filter_range([5, 10, 24, 50, 62, 15]))

# Sınav
# soru 1
# def interleaveStrings(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result

# soru 2
# a
# def factorial(n):
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result
#
# # b
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
#
# # soru 3
# passed = 0
# failed = 0
# total_score = 0

# while True:
#     score = int(input("Enter score: "))
#     if score == -1:
#         break
#     total_score += score
#     if score >= 60:
#         passed += 1
#     else:
#         failed += 1
#
# print(f"Passed: {passed}")
# print(f"Failed: {failed}")
#
# total_students = passed + failed
# if total_students > 0:
#     average = total_score / total_students
#     print(f"Average: {average}")
# else:
#     print("No scores entered")

# soru 4
# 3 8
# [8, 11, 3, 16]
# [8, 11, 3, 16]
# [1, 2, 3, 8]

# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# 
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# 
# print(a, b)
# print(list1)
# print(list2)
# print(list3)






