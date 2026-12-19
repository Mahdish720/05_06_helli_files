# 1
# myfile = open('avali.txt','r')
# mylines = myfile.readlines()
# myfile.close()

# myfile2 = open('dovomi.txt','w')

# output = []
# for i in mylines:
#     if i != '\n':
#         output.append(i)
        
# for i in range(len(output)):
#     if i != len(output) -1:
#         myfile2.write(output[i])
        
# if '\n' not in output[-1]:
#     myfile.write(output[-1])
# else:
#     khat_akhar = output[-1]
#     myfile2.write(khat_akhar[:-1])
    
# myfile2.close()

# ---------
# 2
# def mystr(a):
#     res = ''
#     adad = '0123456789'
    
#     while a != 0:
#         b = a % 10
#         res = adad[b] + res
#         a = a // 10
    
#     return res

# myfile = open('ostad.txt','r')
# mylines = myfile.readlines()
# myfile.close()

# myfile2 = open('shagerd.txt','w')

# for i in range(len(mylines)):
#     myfile2.write(mystr(i+1) + '. ' + mylines[i])
    
# myfile2.close()

# ---------
# 3
# myfile = open('golabi.txt','r')
# matn = myfile.read()
# myfile.close()

# sedadar = 'aAeEoOiIuU'

# myfile2 = open('glb.txt','w')

# output = ''
# for i in matn:
#     if i not in sedadar:
#         output = output + i

# myfile2.write(output)
# myfile2.close()
# ----------------
# 4.1
# kalame1 = input()
# kalame2 = input()

# myfile1 = open('sib.txt','r')
# matn = myfile1.read()
# myfile1.close()

# text = matn.split(kalame1)
# print(text)
# text = kalame2.join(text)
# print(text)

# myfile2 = open('moz_0.txt','w')
# myfile2.write(text)
# myfile2.close()



# 4.2
# kalame1 = input()
# kalame2 = input()

# myfile1 = open('sib.txt','r')
# mylines = myfile1.readlines()
# myfile1.close()

# for i in range(len(mylines)):
#     kalamat = mylines[i].split(' ')
#     for j in range(len(kalamat)):
#         if kalamat[j] == kalame1:
#             kalamat[j] = kalame2
        
#         if kalamat[j] == kalame1 + '\n':
#             kalamat[j] = kalame2 + '\n'
            
#     mylines[i] = ' '.join(kalamat)

# myfile2 = open('moz_1.txt','w')
# myfile2.write(''.join(mylines))
# myfile2.close()

# ------------
# 5
# myfile = open('yek.txt','r')
# lines1 = myfile.readlines()
# myfile.close()

# myfile = open('do.txt','r')
# lines2 = myfile.readlines()
# myfile.close()

# myfile = open('se.txt','w')

# if len(lines1) >= len(lines2):
#     max_length = len(lines1)
# else:
#     max_length = len(lines2)
    
# for i  in range(max_length):
    
#     if i < len(lines1):
#         if i == len(lines1) - 1 and '\n' not in lines1[i]:
#             myfile.write(lines1[i] + '\n')
#         else:
#             myfile.write(lines1[i])
            
    
#     if i < len(lines2):
#         if i == len(lines2) - 1 and '\n' not in lines2[i]:
#             myfile.write(lines2[i] + '\n')
#         else:
#             myfile.write(lines2[i])
            
# myfile.close()
# -------------
# 6
# myfile = open('bozorg.txt','r')
# lines = myfile.readlines()
# myfile.close()

# shomare_ghesmat = 1
# shomare_khat = 0

# file_name = 'qesmate' + str(shomare_ghesmat) + '.txt'
# myfile = open(file_name,'w')


# for line in lines:
#     if shomare_khat < 10:
#         myfile.write(line)
#         shomare_khat = shomare_khat + 1
        
#     else:
#         myfile.close()
#         shomare_ghesmat = shomare_ghesmat + 1
#         file_name = 'qesmate' + str(shomare_ghesmat) + '.txt'
#         myfile = open(file_name,'w')
#         myfile.write(line)
#         shomare_khat = 1
        
# myfile.close()
# -------------
# myfile = open('namoratab.txt','r')
# lines = myfile.readlines()
# myfile.close()
# a = ['sdifoisd\n','sd\n','sdjfoi',10,1,2,100,'3444']

# for i in range(len(lines)):
    
#     for j in range(len(lines) -  1):
        
#         if len(lines[j]) > len(lines[j+1]):
#             temp = lines[j]
#             lines[j] = lines[j+1]
#             lines[j+1] = temp
        
# myfile = open('moratab.txt','w')
# for line in lines:
#     if '\n' not in line:
#         myfile.write(line + '\n')
#     else:
#         myfile.write(line)
# myfile.close()
# ------------------
