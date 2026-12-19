# 1  - 14
# n = input()

# opens = 0
# close = 0
# flag = 1


# for i in n:
#     if i == '(':
#         opens = opens + 1
    
#     if i == ')':
#         close = close + 1
        
#     if close > opens:
#         flag = 0
     
# if flag == 1 and close == opens :
#     print('yes')
# else:
#     print('No')


# ------------
# 2.1
# -1 sokoot 2 , 
# n = input()
# list_n = n.split(" ")
# print(list_n)
# final = ''

# for i in list_n:
#     x = i[0]
#     final = final + x

# print(final)

# ------------------
# salam malas
# 3.10
# n = input()
# res = ''
# for i in n:
#     res = i + res
    
# if n == res:
#     print('khoshtip')
# else:
#     print('zeshtip')
    
# print(res)

# -----------
# 5.17(4.5) , 3 +
# a = input()
# b = input()

# n = int(input())

# t = a[:n-1] + b + a[n-1:]
# ------------
# sokoot  - 1
# 15 -
# 20,23 + 
# a = input()
# b = a[:4] + "-" + a[4:8] + "-" + a[8:12] + "-" + a[12:]
# print(b)
# -------------
# 1.11 
# n = input()
# count = 0
# flag = 1
# for i in n:
#     if i == '(':
#         count = count + 1
#     if i == ')':
#         count = count - 1
        
#     if count < 0:
#         flag = 0

# if count != 0:
#     flag = 0
    
# if flag == 0:
#     print('no')
# else:
#     print('yes')

# ----------
# 2.2
# n = input()
# l = n.split(' ')
# x = ''
# for i in l:
#     x = x + i[0]
    
# print(x)
# -------------
# 3.21
# a = []
# n = input()
# for i in n:
#     a.append(i)

# a.reverse()
# c = ''.join(a)
# print(c)        


# -----
# n = input()
# 'salam'
# x = ''
# for i in n:
#     x = i + x
    
# if n == x:
#     print('khoshtip')
# else:
#     print('badtip')

# ---------
# 5.3
# a = input()
# b = input()
# n = int(input())
# main = a[:n-1] + b + a[n-1:]
# print(main)
# ----------
# 6.14 , 16 -
# n = input()
# print(n[:4]+'-'+n[4:8]+'-'+n[8:12]+'-'+n[12:16])

# -----------
# 7. amir ali + 
# n1 = input()
# n2 = input()
# flag = 1
# for i in n1:
#     if n1.count(i) != n2.count(i):
#         flag = 0
# if len(n1) != len(n2):
#     flag = 0
    
# if flag == 0:
#     print('nist')
# else:
#     print('hast')
    