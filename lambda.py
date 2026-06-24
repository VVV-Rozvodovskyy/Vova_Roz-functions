# # def double(x):
# #     return x*2
# arr = [6.7,89, 3.4, 23.4567, 9.765]
# new_arr = list(map(lambda x: x*2, arr))
# print(new_arr)
# arr1 = ["hello", "apple", "sixseven", "ballerina"]
# new_arr = list(map(lambda x : len(x), arr1))
# print(*new_arr)
arr = [16, 51, 67 , 22]
arr.sort(key=lambda x : (x%10, x))
print(arr)