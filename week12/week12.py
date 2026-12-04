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







