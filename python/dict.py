# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# print(student)




# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# print(student['Age'])




# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# student['Mobile'] = 98910000
# print(student)


# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# student['Age'] = 15
# print(student)


# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# student.pop('Age')
# print(student)


# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# student['Entertainments'] = ['Film', 'Theatre']
# print(student)


# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# student['Father'] = {
# 'FName' : 'Mostafa',
# 'LName' : 'Rezaee'
# }
# print(student)


# random_dictionary = {
# 'string' : 'value',
# 11111111 : 'value'
# }
# print(random_dictionary)


# random_dictionary = {
# [1, 2, 3] : 'value'
# }



# random_dictionary = {
# {'k': 'v'} : 'value'
# }



# students = [
# {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12,
# 'Father': {'FName': 'Mostafa', 'LName': 'Rezaee'},
# 'Entertainments': ['Film', 'Theatre']
# },
# {
# 'FName' : 'Sadra',
# 'LName' : 'Akrami',
# 'Age' : 12,
# 'Father': {'FName': 'Mostafa', 'LName': 'Akrami'},
# 'Entertainments': ['Film', 'Museum', 'TV Show']
# }
# ]
# print(students[0])
# print(students[0]['FName'])
# print(students[1]['Father']['LName'])
# print(students[1]['Entertainments'][1])




# student = {
# 'FName' : 'Ali',
# 'LName' : 'Rezaee',
# 'Age' : 12
# }
# print(student.items())
# for key , value in student.items():
#     print(key,'->',value)


# ----------------------
# 1. amin 4.5
# n = int(input())
# student = {}
# for i in range(n):
#     x = input()
#     y = float(input())
#     student[x] = y
    
# print(student)
# --------------------
# 2. mani , arshai -

# def students(scores):
#     for key, value in scores.items():
#         if value > 15:
#             print(key)
            
# students({'ali':20,'hassan':10,'hossein':18})
# ---------------
# 3.
# def students(dict):
#     a = {}
#     for key , value in dict.items():
#         count = 0
#         for key2,value2 in dict.items():
#             if value == value2:
#                 count = count + 1
#         a[value] = count
        
#     return a

# print(students({'hassan':18,'hossein':18,'mamad':17,'ali':10}))

# --------------------    
# .values(),keys() , in tadris shod
# a = {'x':1,'y':2,'z':3}
# b = {'y':20,'z':30,'w':40}
# {'y':[2,20],'z':[3,30]}

# def common(a,b):
#     result = {}
#     for key , value in a.items():
#         if key in b: #  = key in b.keys()
#             result[key] = [value,b[key]]
            
#     return result

# print(common(a,b))


# -------------
# a = {'ali':['riazi','varzesh'],'hassan':['riazi','shimi']}

# def dars_fun(dict):
#     out = {}
#     for name , dars_list in dict.items():
#         for dars in dars_list:
#             if dars in out:
#                 out[dars].append(name)
#             else:
#                 out[dars] = [name]
#     return out

# print(dars_fun(a))
# -------------------
# 1.etehadi
# n = int(input())
# students = {}
# for i in range(n):
#     x = input()
#     y = float(input())
#     students[x] = y
# print(students)

# -------------------
# 13,8,19 check she hozoor ghiab
# tighollahi...
# def nomre(studens):
#     for i , j in studens.items():
#         if j > 15 :
#             print(i)
    
# nomre({'ali':18,'hassan':10 , 'hossein':18})
# -------------------
# def students(x):
#     out = {}
#     for key , value in x.itmes():
#         count = 0
#         for key2 , value2 in x.itmes():
#             if value2 == value:
#                 count = count + 1
#         out[value] = count
#     return out
# -----------------
# students = {'ali':18,'hassan':10 , 'hossein':18}
# # keys(),values()
# print(students.keys())

# if 'ali' in students.keys():
#     print('hast')

# for key in students:
#     print(key)

# -----------
