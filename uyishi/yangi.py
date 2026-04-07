# lst = [1, 2, 3, 1, 2, 2, 2,2, 3, 3, 3, 5,]
# st = set()
# l_count = []
# st.update(lst)
# for i in st:
#     a = lst.count(i)
#     if a not in l_count:
#         l_count.append(a)
#     else:
#         print(False)
#         break
# else:
#     print(True)

# ------------------------------------------------
# 2-masala

# word = input("satr kiriting: ")
# a =str()
# for i in word:
#     if i.isdigit():
#         a+=i
#     else:
#         a+=","
# a = a.split(",")
# for i in range(a.count("")):
#     a.remove("")
# st = set()
# st.update(a)
# new = " ".join(st)
# print(new)  

# 3-masala

# nums = [8,1,4,3,9,0]
# lst = []
# for i in nums:
#     count_s = 0
#     for x in nums:
#         if i > x:
#             count_s+=1
#     lst.append(count_s)
# print(lst)    

# 4-masala
# word = input("satr kiriting: ")
# a =str()
# for i in word:
#     if i.isdigit():
#         a+=i
#     else:
#         a+=","
# a = a.split(",")
# for i in range(a.count("")):
#     a.remove("")
# new = []    
# for i in a:    
#     i = int(i)
#     new.append(i)
# yangi = sorted(new)
# if new == yangi:
#     print(True)
# else:
#     print(False)