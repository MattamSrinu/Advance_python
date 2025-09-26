#sum of both diagonals
matrix1=[[1,2,6,9,6],
        [8,2,4,2,7],
        [4,6,1000,3,7],
        [35,26,84,96,75],
        [47,89,63,58,62]]
matrix=[[6,9,6],
                  [8,2,4],
                  [4,3,7]]
s=0
for i in range(len(matrix)):
    s+=matrix[i][i]+matrix[i][len(matrix)-i-1]
print(s)


list1=["6843","4441","8885","6667","2229"]
list2=list1
for i in list2:
    empty=""
    i=0
    for j in i:
        if int(j)%2==0 and int(j) not in empty:
            empty+=j
        else:
            empty[i]=j
            i+=1
    list1.append(list1[i])
print(list1)

list1=["6843","4441","8885","6667","2229"]
list2=list1
k=0
for i in list(list2):
    str1=""
    str2=""
    for j in i:
        if int(j)%2==0:
            str1+=j
        else:
            str2+=j
    list1[k]=str2+str1
    k+=1
print(list1)

str1="a[3]b[2]c[3]"
str2=""
d=""
for a in str1:
    if a.isalpha():
        d=a
    elif a.isalnum():
        str2+=int(a)*d
print(str2)
